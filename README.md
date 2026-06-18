# الزبارة · Al Zubarah — Interactive Storybook

A bilingual (Arabic + English) interactive storybook for children (~5–9), based on
*Al Zubarah: A Treasure Between the Fort's Walls* by **Moza Thani Al-Thani**.

You follow a **hoopoe (hudhud)** that hears of a treasure hidden in Al Zubarah Fort and
wonders who deserves it — the sheikhas of the caravan, the Sheikh, or Al-Sirdal the
pearl-diver — before realizing the real treasure is the **heritage itself**, kept in the
fort walls for all the children of the homeland.

This is a **separate, standalone game** from the 3D flying game in the parent folder
(`../index.html`). Nothing there was modified.

## Mini-games (woven into the story)
The story pauses for a mini-game between pages, each one leading into the next scene:
- **After page 2 → 🕊️ Flying game:** drag the hoopoe up/down to dodge clouds & palms and reach the
  Sheikh's house (3 hearts, forgiving — never a dead end). → page 3
- **After page 3 → 🦪 Pearl hunt:** tap to collect all 8 pearls from the sea. → page 4
- **After page 4 → 🧩 Puzzle:** tap two tiles to swap and rebuild the caravan picture (3×3). → page 5

Every mini-game has a **Skip** button (teacher/accessibility); no timers, no losing. The sequence is
the `FLOW` array in `index.html`; engines are `startFly` / `startHunt` / `startPuzzle`. The puzzle
image is `art/puzzle_caravan.jpg` (rebuild via `tools/` if the art changes). Sprites are pre-cropped
to their artwork (originals in `art/_pad/`) so everything sits on the ground/sea line — no walls used.

## Run it locally
It must be served over HTTP (no build step, all paths are relative):
```bash
# from this /game folder
python -m http.server 5510
# open http://localhost:5510
```

## Host on GitHub Pages (for the student QR code)
This folder is self-contained and uses only **relative paths**, so it works from a
GitHub Pages sub-path (`https://<user>.github.io/<repo>/`). A `.nojekyll` file is included
so GitHub serves the assets as-is.

GitHub Pages only serves from the **repo root** or a **`/docs`** folder, so do ONE of:
- **Dedicated repo (simplest):** create a new repo and put the *contents of this `game/`
  folder* at the repo root. Then: repo **Settings → Pages → Build from branch → `main` / root**.
- **Subfolder of an existing repo:** copy these contents into a **`docs/`** folder and set
  Pages to **`main` / `/docs`**.

Your site URL will look like `https://<user>.github.io/<repo>/`. **Send me that URL** and I'll
regenerate the QR to point at it:
```bash
python tools/make_qr.py "https://<user>.github.io/<repo>/"
```
This rewrites `qr.png` (plain) and `qr-card.png` (printable, titled). Over HTTPS the storybook
also installs to the home screen and works **offline** after the first load (service worker).

## How to play
- **Tap anywhere**, press the **Next** button, swipe, or use **← / → / Space** to turn pages.
- The **Back** button (bottom-left) and the **home** icon (top-left) return / restart.
- On the *"Who deserves the treasure?"* page, tap any of the three cards — **there is no
  wrong answer**; each gives a gentle reply, then you keep reading.
- Top-right toggles: **speaker** (gentle sound effects, on) and **read-aloud**
  (text-to-speech narration, off by default — uses the device's voices).

## Design
Built with the **ui-ux-pro-max** skill's recommendations:
- **Style:** Claymorphism (soft, chunky, toy-like) — best-fit for children's apps.
- **Palette:** warm desert — playful orange `#F97316` + trust blue `#2563EB` on cream
  `#FFF7ED`, matching the book's watercolor art.
- **Type:** Fredoka + Nunito (Latin), Baloo Bhaijaan 2 + Tajawal (Arabic, with tashkeel).
- **Accessibility:** respects `prefers-reduced-motion`, visible keyboard focus, AA text
  contrast, Back/Restart for user freedom, no fail states, no timers, no score.

## Editing
Everything is in **`index.html`** (one file, commented):
- **`SCENES`** — the story data: each scene's `layers` (which art appears where: `l`=left%,
  `b`=bottom% / `t`=top%, `w`=width%, `z`, `cls` animation, `depth` parallax), plus the
  bilingual `ar` / `en` narration. Scene `s6` holds the three `options` (the choice).
- **`art/`** — the watercolor cut-outs, copied from the parent project's `art/` folder.
- Design tokens live in the `:root` CSS block at the top.
