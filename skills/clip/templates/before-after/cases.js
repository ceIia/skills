// Content of the before/after review page. index.html renders it; edit only this file.
// Files the page expects, next to index.html:
//   videos/before/<n>.mp4, videos/before/<n>.jpg (poster), videos/after/<n>.mp4, videos/after/<n>.jpg
//   img/before/<prefix>-<view>.jpg, img/after/<prefix>-<view>.jpg   (one still per view, optional)
// Encode each take with:
//   ffmpeg -i take.webm -c:v libx264 -crf 28 -preset veryfast -pix_fmt yuv420p -movflags +faststart <n>.mp4

window.PAGE = {
  title: "Two cases, before and after",
  lede: "Each case was replayed on the real app with the same files and data. Before is main, after is the branch. Recordings and screens are raw, nothing edited.",
  beforeLabel: "Before (main)",
  afterLabel: "After (branch)",
  links: [{ text: "PR #000", href: "https://example.com/pr/000" }],
  status: { text: "2 of 2 cases fixed", ok: true },
  note: "Fictional records, test database",
}

// One entry per case. `seen`: what the person saw. `why`: the cause. `change`: what the change does.
window.CASES = [
  {
    n: 1, id: "case-1", short: "Filter lost",
    title: "Saved filter lost on refresh",
    seen: "The filter reset after a reload.",
    why: "It lived only in memory.",
    change: "It is kept in the URL.",
    prefix: "1-filter",
    views: ["user", "admin"],
  },
  {
    n: 2, id: "case-2", short: "New screen",
    title: "A state that had no screen before",
    seen: "Nothing told the user what to do next.",
    why: "The state existed in the data but no screen handled it.",
    change: "A new message explains the state and offers the next step.",
    prefix: "2-new",
    views: ["user", "user-after-keep"],
  },
]

// Label of each view, shown above its still pair.
window.VIEWS = {
  "user": "User screen",
  "user-after-keep": "User screen after \"Keep anyway\"",
  "admin": "Admin",
}

// Views that only exist after the change: the before side shows a placeholder.
window.NO_BEFORE = ["user-after-keep"]

// Chapter links under each player: "before/<n>" or "after/<n>" -> [[seconds, label], ...]
window.CHAPTERS = {
  "before/1": [[0, "User screen"], [9, "Admin"]],
  "after/1": [[0, "User screen"], [8, "Admin"]],
}

// Overview page, below the case list.
window.NOTES = [
  { title: "Also fixed, found by the review", items: ["One line per extra fix, in plain words."] },
  { title: "Worth checking", items: ["New wording the reviewer should read.", "Size of the change, production lines vs tests."] },
]
