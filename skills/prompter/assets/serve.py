#!/usr/bin/env python3
"""One small server for the prompter.

Serves the folder (prompter, player, script.md, video.mp4) on 127.0.0.1 with
HTTP Range (206, so the video can seek) and no caching, and appends comments
POSTed to /comments to comments.jsonl.

Usage: python3 -I serve.py [folder] [--port 8765] [--lang en|fr]
If the port is taken it tries the next ones and prints the one it got.
"""
import argparse
import datetime
import functools
import http.server
import json
import os
import re
import socket
import sys
import threading

MAX_BODY = 64 * 1024
LOCK = threading.Lock()


class Handler(http.server.SimpleHTTPRequestHandler):
    comments_path = 'comments.jsonl'

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()

    def send_head(self):
        self._left = None
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        m = re.fullmatch(r'bytes=(\d*)-(\d*)', rng.strip())
        if not m or (m.group(1) == '' and m.group(2) == ''):
            return super().send_head()  # multi-range or junk: send the whole file
        size = os.path.getsize(path)
        if m.group(1) == '':  # suffix range: the last N bytes
            start, end = max(0, size - int(m.group(2))), size - 1
        else:
            start = int(m.group(1))
            end = int(m.group(2)) if m.group(2) else size - 1
        end = min(end, size - 1)
        if start >= size or start > end:
            self.send_response(416)
            self.send_header('Content-Range', 'bytes */%d' % size)
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None
        f = open(path, 'rb')
        f.seek(start)
        self._left = end - start + 1
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.send_header('Content-Length', str(self._left))
        self.end_headers()
        return f

    def copyfile(self, src, dst):
        try:
            left = getattr(self, '_left', None)
            if left is None:
                return super().copyfile(src, dst)
            while left > 0:
                b = src.read(min(65536, left))
                if not b:
                    break
                dst.write(b)
                left -= len(b)
        except (BrokenPipeError, ConnectionResetError):
            pass  # the browser dropped a range request while seeking: normal

    def do_POST(self):
        if self.path.split('?')[0] != '/comments':
            self.send_error(404)
            return
        origin = self.headers.get('Origin')
        if origin and not re.match(r'^https?://(127\.0\.0\.1|localhost)(:\d+)?$', origin):
            self.send_error(403)
            return
        n = int(self.headers.get('Content-Length') or 0)
        if n <= 0 or n > MAX_BODY:
            self.send_error(413 if n > MAX_BODY else 400)
            return
        try:
            d = json.loads(self.rfile.read(n).decode('utf-8'))
            if not isinstance(d, dict):
                raise ValueError
        except Exception:
            self.send_error(400, 'expected a JSON object')
            return
        d['at'] = datetime.datetime.now().isoformat(timespec='seconds')
        with LOCK:
            with open(self.comments_path, 'a', encoding='utf-8') as f:
                f.write(json.dumps(d, ensure_ascii=False) + '\n')
        self.send_response(204)
        self.end_headers()

    def log_message(self, *a):
        pass


def port_busy(port):
    s = socket.socket()
    s.settimeout(0.3)
    try:
        return s.connect_ex(('127.0.0.1', port)) == 0
    finally:
        s.close()


def main():
    ap = argparse.ArgumentParser(description='Serve a prompter folder.')
    ap.add_argument('folder', nargs='?', default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--lang', default='')
    a = ap.parse_args()
    folder = os.path.abspath(os.path.expanduser(a.folder))
    if not os.path.isdir(folder):
        sys.exit('No such folder: %s' % folder)
    Handler.comments_path = os.path.join(folder, 'comments.jsonl')
    handler = functools.partial(Handler, directory=folder)
    srv = None
    for port in range(a.port, a.port + 50):
        if port_busy(port):
            continue
        try:
            srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
            break
        except OSError:
            continue
    if srv is None:
        sys.exit('No free port between %d and %d.' % (a.port, a.port + 49))
    port = srv.server_address[1]
    q = '?lang=' + a.lang if a.lang else ''
    if port != a.port:
        print('Port %d is taken, using %d.' % (a.port, port))
    print('Serving %s' % folder)
    print('  Prompter: http://127.0.0.1:%d/%s' % (port, q))
    print('  Player:   http://127.0.0.1:%d/player.html%s  (or press O in the prompter)' % (port, q))
    print('Open both in the same browser. Stop with Ctrl+C.')
    sys.stdout.flush()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
