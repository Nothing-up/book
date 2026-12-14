# Nothing Up

The manuscript, footnote sidecars, EPUB build scripts, and built artifacts for *Nothing Up*.

## Layout

- `book.md`, `dedication.md`, `about.md`, `how-this-book-was-written.md`, `the-beats.md`, `plan.md`, `decisions.md` — front/back matter and working record
- `01-did-he-who-made-the-lamb-make-thee/` through `05-the-falconer/` — the five parts (chapters `.md` and footnote/question sidecars `.notes.md`)
- `epub/` — EPUB builder scripts, cover art, and build log (`epub/README.md`)
- `dist/` — published build artifacts consumed by `Nothing-up/site`:
  - `nothing-up-my-sleeve.epub`
  - `cover.jpg`
  - `diagrams/`
  - `book.json`
  - `book-catalogue.json`

## Consuming in `Nothing-up/site`

This repo is installed as `@nothingup/book` (`github:Nothing-up/book`) in `Nothing-up/site`.
When a new version is built and committed here, update the lockfile in `site` (`pnpm update @nothingup/book`).
