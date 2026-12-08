// Renders the stage images build.py needs: bg.png and mask.png, plus intro.png and outro.png
// when titles are given (cards are off by default in build.py; only render them if asked).
//
//   npx tsx stage.ts --out stage/ --url app.example.com [--ground pastel|dark]
//        [--icon /abs/logo.png] [--title "…" --sub "…"] [--outro "…" --outro-sub "…"]
import { chromium } from "playwright"
import { mkdirSync, readFileSync, writeFileSync } from "node:fs"
import { dirname, join, resolve } from "node:path"
import { fileURLToPath } from "node:url"

const args = process.argv.slice(2)
const opt = (name: string, fallback = "") => {
  const i = args.indexOf(`--${name}`)
  return i >= 0 && args[i + 1] !== undefined ? args[i + 1] : fallback
}
const out = resolve(opt("out", "stage"))
const ground = opt("ground", "pastel") === "dark" ? "dark" : ""
const icon = opt("icon") ? `file://${resolve(opt("icon"))}` : ""
const esc = (s: string) => s.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;")
const here = dirname(fileURLToPath(import.meta.url))
const base = readFileSync(join(here, "stage.html"), "utf8")
  .replaceAll("{{URL}}", esc(opt("url", "app.example.com")))
  .replaceAll("{{ICON}}", icon)
const drop = (s: string, tag: string) => s.replace(new RegExp(`<!--${tag}-->[\\s\\S]*?<!--/${tag}-->`), "")
const card = (title: string, sub: string) =>
  drop(base, "WIN").replace("{{MODE}}", ground).replace("{{TITLE}}", esc(title)).replace("{{SUB}}", esc(sub))

const variants: Record<string, string> = {
  bg: drop(base, "CARD").replace("{{MODE}}", ground),
  mask: drop(base, "CARD").replace("{{MODE}}", "mask"),
}
if (opt("title")) variants.intro = card(opt("title"), opt("sub"))
if (opt("outro")) variants.outro = card(opt("outro"), opt("outro-sub"))

mkdirSync(out, { recursive: true })
// Playwright's own Chromium if installed, else the system Chrome.
const browser = await chromium.launch().catch(() => chromium.launch({ channel: "chrome" }))
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
for (const [name, html] of Object.entries(variants)) {
  const file = join(out, `${name}.html`)
  writeFileSync(file, html)
  await page.goto(`file://${file}`)
  await page.evaluate(() => document.fonts.ready)
  await page.waitForTimeout(200)
  await page.screenshot({ path: join(out, `${name}.png`) })
}
await browser.close()
console.log(`stage images in ${out}: ${Object.keys(variants).join(", ")}`)
