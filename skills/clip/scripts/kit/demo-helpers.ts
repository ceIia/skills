// Helpers for a quick produced demo: a fake eased cursor, deliberate pauses,
// and a recorder that keeps Chrome's own frames with their real timestamps.
// Playwright only drives the page. Frames come from CDP, never from `video: 'on'`.
import type { CDPSession, Locator, Page } from "@playwright/test"
import { existsSync, mkdirSync, writeFileSync } from "node:fs"
import { join } from "node:path"

export const contextOptions = {
  viewport: { width: 1280, height: 800 },
  deviceScaleFactor: 2,
  colorScheme: "light" as const,
}

const now = () => Date.now() / 1000

/** Init script: draws an arrow cursor that follows the mouse and shrinks on press. */
export function cursor() {
  const install = () => {
    if (document.getElementById("demo-cursor")) return
    const el = document.createElement("div")
    el.id = "demo-cursor"
    el.innerHTML =
      '<svg width="22" height="26" viewBox="0 0 20 24"><path d="M2 1.5v17.2l4.3-4.1 2.9 6.6 3-1.3-2.9-6.5H16L2 1.5Z" fill="#111" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>'
    Object.assign(el.style, {
      filter: "drop-shadow(0 2px 3px rgb(0 0 0 / 35%))",
      left: "0",
      top: "0",
      pointerEvents: "none",
      position: "fixed",
      transform: "translate(900px, 500px)",
      zIndex: "2147483647",
    })
    document.documentElement.append(el)
    const arrow = el.firstElementChild as HTMLElement
    arrow.style.transformOrigin = "2px 2px"
    arrow.style.transition = "transform 120ms"
    addEventListener("mousemove", (e) => (el.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`))
    addEventListener("mousedown", () => (arrow.style.transform = "scale(0.85)"))
    addEventListener("mouseup", () => (arrow.style.transform = "scale(1)"))
  }
  if (document.readyState === "loading") addEventListener("DOMContentLoaded", install)
  else install()
}

type Point = { x: number; y: number }
type Mode = "screencast" | "screenshot"

/**
 * mode "screencast": CDP Page.startScreencast. Frames come out at the CSS size (1280 px wide)
 *   whatever deviceScaleFactor says. Smooth and cheap. build.py places them 1:1.
 * mode "screenshot": loops Page.captureScreenshot at the context's DPR (2560 px wide).
 *   Sharper text, fewer frames per second. build.py downscales to 1280 with lanczos.
 */
export class Recorder {
  frames: [number, string][] = []
  cuts: [number, number][] = []
  private cdp!: CDPSession
  private last: Point = { x: 900, y: 500 }
  private stopped = false
  private loop?: Promise<void>
  private restart = () => {
    if (!this.stopped && this.mode === "screencast") void this.startCast().catch(() => {})
  }

  constructor(
    public page: Page,
    public directory: string,
    public mode: Mode = "screencast",
  ) {
    if (existsSync(join(directory, "frames.json"))) throw Error(`A take already exists in ${directory}. Use a new folder.`)
    mkdirSync(join(directory, "frames"), { recursive: true })
  }

  private save(data: string, ts: number) {
    const file = join(this.directory, "frames", `${String(this.frames.length).padStart(6, "0")}.jpg`)
    writeFileSync(file, Buffer.from(data, "base64"))
    this.frames.push([ts, file])
  }

  private startCast() {
    return this.cdp.send("Page.startScreencast", { everyNthFrame: 1, format: "jpeg", quality: 92 })
  }

  async start() {
    await this.page.addInitScript(cursor)
    await this.page.evaluate(cursor)
    await this.page.mouse.move(this.last.x, this.last.y)
    this.cdp = await this.page.context().newCDPSession(this.page)
    if (this.mode === "screencast") {
      this.cdp.on("Page.screencastFrame", (frame) => {
        this.save(frame.data, frame.metadata.timestamp ?? now())
        void this.cdp.send("Page.screencastFrameAck", { sessionId: frame.sessionId }).catch(() => {})
      })
      this.page.on("load", this.restart)
      await this.startCast()
    } else {
      // Page.captureScreenshot alone returns CSS-size images; a clip with scale = DPR gives device pixels.
      // The clip is in document coordinates, so it follows the scroll position.
      // Read the DPR once: after a clipped capture the page reports devicePixelRatio 1.
      const size = this.page.viewportSize() ?? { width: 1280, height: 800 }
      const scale = await this.page.evaluate(() => devicePixelRatio)
      this.loop = (async () => {
        while (!this.stopped) {
          const ts = now()
          try {
            const [x, y] = await this.page.evaluate(() => [scrollX, scrollY])
            const clip = { x, y, width: size.width, height: size.height, scale }
            const shot = await this.cdp.send("Page.captureScreenshot", { format: "jpeg", quality: 92, clip })
            this.save(shot.data, ts)
          } catch {
            await new Promise((r) => setTimeout(r, 30)) // page navigating
          }
        }
      })()
    }
  }

  /** Runs fn and drops its frames from the cut (server waits, redirects). build.py crossfades over the gap. */
  async cut(fn: () => Promise<unknown>) {
    const t0 = now()
    await fn()
    await this.page.waitForTimeout(250)
    this.cuts.push([t0, now()])
  }

  async pause(ms = 1800) {
    await this.page.waitForTimeout(ms)
  }

  /** Cubic in-out glide: 32 steps, 12 ms apart. Scrolls the target into view first if needed. */
  async glide(target: Locator | Point, steps = 32) {
    let p: Point
    if ("x" in target) p = target
    else {
      let b = await target.boundingBox()
      if (!b) throw Error("Target not found")
      const h = this.page.viewportSize()?.height ?? 800
      if (b.y < 0 || b.y + b.height > h) {
        await target.evaluate((el) => el.scrollIntoView({ behavior: "smooth", block: "center" }))
        await this.pause(1200)
        b = await target.boundingBox()
        if (!b) throw Error("Target disappeared after scroll")
      }
      p = { x: b.x + b.width / 2, y: b.y + b.height / 2 }
    }
    for (let i = 1; i <= steps; i++) {
      const t = i / steps
      const e = t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2
      await this.page.mouse.move(this.last.x + (p.x - this.last.x) * e, this.last.y + (p.y - this.last.y) * e)
      await this.page.waitForTimeout(12)
    }
    this.last = p
  }

  /** Glide, rest 180 ms, press 90 ms, release. */
  async tap(target: Locator) {
    await this.glide(target)
    await this.pause(180)
    await this.page.mouse.down()
    await this.pause(90)
    await this.page.mouse.up()
  }

  async type(target: Locator, text: string, delay = 140) {
    await this.tap(target)
    await target.pressSequentially(text, { delay })
    await this.pause(350)
  }

  /** Cursor's job is done: glide it to the corner and fade it out, so no idle cursor sits on the result. */
  async park() {
    const s = this.page.viewportSize() ?? { width: 1280, height: 800 }
    await this.glide({ x: s.width - 30, y: s.height - 30 }, 24)
    await this.page.evaluate(() => {
      const el = document.getElementById("demo-cursor")
      if (el) Object.assign(el.style, { transition: "opacity 300ms ease", opacity: "0" })
    })
    await this.pause(350)
  }

  async finish() {
    this.stopped = true
    if (this.mode === "screencast") {
      this.page.off("load", this.restart)
      await this.cdp.send("Page.stopScreencast").catch(() => {})
    } else await this.loop
    await this.cdp.detach().catch(() => {})
    if (!this.frames.length) throw Error("No frames recorded")
    // Screencast only sends frames when something changes: keep the final still hold.
    this.frames.push([now(), this.frames[this.frames.length - 1][1]])
    writeFileSync(
      join(this.directory, "frames.json"),
      JSON.stringify({ schema: 2, mode: this.mode, frames: this.frames, cuts: this.cuts }, null, 1),
    )
  }
}
