// A short original lo-fi loop: FM electric piano, soft boom-bap drums, vinyl.
// Optional, off by default. Usage: bun lofi.ts <seconds> out.wav
const sr = 44100
const seconds = Number(process.argv[2] ?? 60)
const n = Math.floor(sr * seconds)
const L = new Float32Array(n)
const R = new Float32Array(n)
const beat = 60 / 74
const bar = beat * 4
const midi = (m: number) => 440 * 2 ** ((m - 69) / 12)
let seed = 7
const rand = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296)

const chords = [
  [50, 60, 64, 65, 69], // Dm9
  [43, 53, 59, 64, 69], // G13
  [48, 59, 62, 64, 67], // Cmaj9
  [45, 55, 59, 60, 64], // Am9
]
const bass = [38, 43, 36, 45]

function epiano(start: number, note: number, vel: number, length: number) {
  const f = midi(note)
  const s0 = Math.floor(start * sr)
  const len = Math.min(n - s0, Math.floor((length + 1.2) * sr))
  let phase = 0
  for (let i = 0; i < len; i++) {
    const t = i / sr
    const k = s0 + i
    const drift = 1 + 0.0035 * Math.sin(2 * Math.PI * 0.45 * (k / sr))
    phase += (2 * Math.PI * f * drift) / sr
    const index = 1.6 * Math.exp(-t * 3.2) + 0.22
    const env = Math.min(1, t / 0.006) * Math.exp(-t * 0.9) * (t > length ? Math.exp(-(t - length) * 6) : 1)
    const tone = Math.sin(phase + index * Math.sin(phase)) + 0.05 * Math.sin(phase * 14) * Math.exp(-t * 28)
    const v = tone * env * vel * 0.085
    const trem = 0.14 * Math.sin(2 * Math.PI * 4.2 * (k / sr))
    L[k] += v * (1 + trem)
    R[k] += v * (1 - trem)
  }
}

function sub(start: number, note: number, length: number) {
  const f = midi(note)
  const s0 = Math.floor(start * sr)
  const len = Math.min(n - s0, Math.floor(length * sr))
  for (let i = 0; i < len; i++) {
    const t = i / sr
    const env = Math.min(1, t / 0.02) * Math.min(1, (length - t) / 0.08) * Math.exp(-t * 0.6)
    const v = (Math.sin(2 * Math.PI * f * t) + 0.25 * Math.sin(4 * Math.PI * f * t)) * env * 0.11
    L[s0 + i] += v
    R[s0 + i] += v
  }
}

function kick(start: number, vel = 1) {
  const s0 = Math.floor(start * sr)
  let phase = 0
  for (let i = 0; i < 0.45 * sr && s0 + i < n; i++) {
    const t = i / sr
    phase += (2 * Math.PI * (48 + 70 * Math.exp(-t * 32))) / sr
    const v = Math.sin(phase) * Math.exp(-t * 7.5) * 0.32 * vel
    L[s0 + i] += v
    R[s0 + i] += v
  }
}

function snare(start: number) {
  const s0 = Math.floor(start * sr)
  let lp = 0
  for (let i = 0; i < 0.3 * sr && s0 + i < n; i++) {
    const t = i / sr
    const noise = rand() * 2 - 1
    lp += 0.25 * (noise - lp)
    const v = (lp * 0.5 * Math.exp(-t * 16) + Math.sin(2 * Math.PI * 185 * t) * 0.18 * Math.exp(-t * 30)) * 0.42
    L[s0 + i] += v * 0.95
    R[s0 + i] += v
  }
}

function hat(start: number, vel: number) {
  const s0 = Math.floor(start * sr)
  let prev = 0
  for (let i = 0; i < 0.08 * sr && s0 + i < n; i++) {
    const t = i / sr
    const noise = rand() * 2 - 1
    const hp = noise - prev
    prev = noise
    const v = hp * Math.exp(-t * 70) * 0.035 * vel
    L[s0 + i] += v * 0.8
    R[s0 + i] += v
  }
}

const bars = Math.ceil(seconds / bar)
for (let b = 0; b < bars; b++) {
  const t0 = b * bar
  const c = chords[b % 4]!
  c.forEach((note, j) => epiano(t0 + j * 0.016, note, 1, beat * 2.5))
  c.slice(1).forEach((note, j) => epiano(t0 + beat * 2.5 + j * 0.012, note, 0.5, beat * 1.4))
  sub(t0, bass[b % 4]!, beat * 2.4)
  sub(t0 + beat * 2.58, bass[b % 4]!, beat * 1.3)
  if (b >= 1) {
    kick(t0)
    kick(t0 + beat * 1.58, 0.7)
    kick(t0 + beat * 2.58, 0.85)
    snare(t0 + beat)
    snare(t0 + beat * 3)
    for (let e = 0; e < 8; e++) {
      const swing = e % 2 ? 0.58 : 0
      hat(t0 + beat * (Math.floor(e / 2) + swing), e % 2 ? 0.6 : 1)
    }
  }
}

// Vinyl: soft hiss and the odd crackle.
let hiss = 0
for (let k = 0; k < n; k++) {
  hiss += 0.08 * (rand() * 2 - 1 - hiss)
  let v = hiss * 0.02
  if (rand() < 0.00012) v += (rand() * 2 - 1) * 0.12
  L[k] += v
  R[k] += v
}

// Warm it up: gentle low-pass and soft saturation.
let l = 0
let r = 0
const a = 1 - Math.exp((-2 * Math.PI * 3600) / sr)
let peak = 0
for (let k = 0; k < n; k++) {
  l += a * (L[k]! - l)
  r += a * (R[k]! - r)
  L[k] = Math.tanh(l * 1.3)
  R[k] = Math.tanh(r * 1.3)
  peak = Math.max(peak, Math.abs(L[k]!), Math.abs(R[k]!))
}

const data = Buffer.alloc(n * 4)
for (let k = 0; k < n; k++) {
  data.writeInt16LE(Math.round((L[k]! / peak) * 0.89 * 32767), k * 4)
  data.writeInt16LE(Math.round((R[k]! / peak) * 0.89 * 32767), k * 4 + 2)
}
const header = Buffer.alloc(44)
header.write("RIFF", 0)
header.writeUInt32LE(36 + data.length, 4)
header.write("WAVEfmt ", 8)
header.writeUInt32LE(16, 16)
header.writeUInt16LE(1, 20)
header.writeUInt16LE(2, 22)
header.writeUInt32LE(sr, 24)
header.writeUInt32LE(sr * 4, 28)
header.writeUInt16LE(4, 32)
header.writeUInt16LE(16, 34)
header.write("data", 36)
header.writeUInt32LE(data.length, 40)
await Bun.write(process.argv[3] ?? "lofi.wav", Buffer.concat([header, data]))