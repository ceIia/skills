// Example take. Copy it next to your app's Playwright tests, change the steps, run:
//   OUT=/abs/path/take-1 npx playwright test example.spec.ts --reporter=line
// Then: python3 build.py $OUT/frames.json demo-v1.mp4 --stage <stage dir>
import { expect, test } from "@playwright/test"

import { contextOptions, Recorder } from "./demo-helpers"

test.use(contextOptions) // 1280×800, DPR 2

test("demo", async ({ page }) => {
  test.setTimeout(240_000)
  const rec = new Recorder(page, process.env.OUT ?? "take-1", "screencast") // or "screenshot" for sharper text

  await page.goto("/") // baseURL from your Playwright config
  await expect(page.getByRole("heading").first()).toBeVisible()
  await rec.start()
  await rec.pause(1800) // let the viewer see where we are

  await rec.tap(page.getByRole("button", { name: "New project" }))
  await rec.pause(1400)
  await rec.type(page.getByRole("textbox", { name: "Name" }), "Spring launch")
  await rec.pause(1600)

  // A server wait or redirect: its frames are cut, the build crossfades over the gap.
  await rec.cut(async () => {
    await rec.tap(page.getByRole("button", { name: "Create" }))
    await expect(page.getByRole("heading", { name: "Spring launch" })).toBeVisible({ timeout: 15_000 })
  })

  await rec.pause(6000) // hold the result: 4–9 s
  await rec.park()
  await rec.pause(1200)
  await rec.finish()
})
