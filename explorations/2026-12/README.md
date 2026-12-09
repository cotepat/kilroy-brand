# Exploration 1 (2026-12): the logo search

> Archive. This is the README of the first round, kept as it was written.
> Paths below are relative to this folder (`logos/`, `board/`), except the
> final files, which have moved: `kilroy-dessin.svg` and the source PNG to
> `/logos/master/`, `favicon-dessin-32.svg` (now `favicon-32.svg`) and
> `favicon-16.svg` to `/logos/favicon/`. What was decided is in
> `/DECISIONS.md`. `board/dir_k.py` still reads those files by their old
> names: it no longer runs as is.


The look and the mark shared by the Kilroy software: Kilroy FP, Kilroy's guitar
factory (KGF) and ATS (the sp500 project, not a product yet).

Board (exploration 1): https://claude.ai/artifact/X7LHhXu6MLm4s271BN3oAS
Its source is in `board/` (`gen.py`, `main.py` generate `board/project/`).

## Where things stand (2026-12-08)

- **The family look already exists.** KGF's dark "Night shift" and KFP's
  Graphite share the ground `#0c0d0f`, the surface `#131518` and Geist.
  KGF's `docs/ui-style.md` is already written as "the look shared by all my
  apps", with "one accent, amber" for all of them. KFP does not follow that
  (blue for links, the text colour for primary buttons). So the colour is
  an open choice: amber for the whole family (as ui-style.md says), or one
  colour per product (which means amending ui-style.md).
- **ATS** is off-family: Mantine defaults, system font, a blue shield favicon.
- **Nothing in the apps has been changed yet.** Waiting on the choice of a
  direction.

## The system, as proposed

| | Dark | Light |
|---|---|---|
| Ground | `#0c0d0f` | `#f4f4f2` |
| Surface | `#131518` | `#ffffff` |
| Card | `#1a1d21` | `#ecece9` |
| Raise | `#23272c` | `#e2e2de` |

If one colour per product is chosen (proposal, not decided):

| Product | Dark | Light | Note |
|---|---|---|---|
| Kilroy FP | text colour (`#e8e9eb`) | `#17181a` | neutral on purpose: in KFP blue means a link, magenta a decision, teal an assumption, violet the assistant; a brand colour would collide |
| KGF | `#f5a524` | `#b86e00` | already in place |
| ATS | `#9f8cff` | `#5b45d6` | proposed; kept away from green and red, which read as gain and loss |

Type: Geist for words, Geist Mono (tabular) for numbers. KFP's Light and Navy
looks use Plus Jakarta and Manrope: Geist is the brand face, not a rule for
every look.

The mark is **one colour, drawn in `currentColor`**, so it takes the text
colour or the product's colour in every look (as KFP's `KilroyMark` does).

## Logo directions (`logos/`)

- `a-kilroy-epure.svg` — Kilroy redrawn: hairs, head, nose, fingers on the wall.
- `b-les-yeux.svg` — the eyes and the nose over the wall.
- `c-par-dessus.svg` — the app's tile is the wall; the head peeks over it.
  Draw it in the product colour directly (it is its own tile).
- `d-mot-symbole.html` + `d-icone-o-sur-le-mur.svg` — the KILROY wordmark, its
  O peeking over the wall; the icon keeps the O and the wall.

- `e-monoline.svg` (48 px and up) + `e-monoline-petit.svg` (16–32 px) — after a
  ChatGPT round (2026-12-08): monoline head, pill eyes, the long nose in
  front of the wall, knuckles gripping it. Lockups: "Kilroy" in lower case
  under the drawing; a badge where Kilroy peeks over the edge.
- `f-pixel-16.svg`, `f-pixel-24.svg`, `f-pixel-mot.svg` — Kilroy drawn on the
  pixel grid (16×16 for the favicon, 24×24 8-bit with hands, a pixel
  wordmark). Use at whole multiples of the grid (16, 32, 48…). Generated
  with `board/pix.py`.
- `g-minimal-pixel.svg` — the minimal head on the wall, plus a trail of three
  pixels in `var(--kilroy-accent)`: the mark stays one colour, only the
  pixels take the product's colour. Same accent after the "Kilroy" wordmark.
- `h-hybride.svg` — after the 4th ChatGPT round: a tall head drawn in one
  line whose right shoulder breaks into pixels, two pixels flying off in
  `var(--kilroy-accent)`, oval eyes, the nose over the wall, fingers gripping
  it. For 24 px and up; under that, `f-pixel-16.svg` is its favicon.

Checked at 16, 24, 32, 48, 64 px on dark and light (headless Chromium).
The current KFP mark (`KilroyFP/frontend/public/kilroy-fp.svg`) is the
starting point of A.

## Current lead (2026-12-08): the owner's drawing

- `kilroy-dessin.svg` — the owner's drawing (`logos/source/Kilroy Teal Accent
  Logo.png`, its text removed), traced with potrace (`board/trace.cjs`, the
  source upscaled ×4 and blurred first). The line takes `currentColor`, the
  two pixels `var(--kilroy-accent)` (teal `#00c48c` in the source). Under it,
  "Kilroy" in Geist 700, tracking −0.04em, font-size ≈ 0.39 × the drawing's width.
  The trace has small nicks at the stair corners, visible only very large:
  redraw by hand before production.
- `favicon-dessin-32.svg` — 32 px and up: the drawing cropped to head and
  hands, its line thickened (a stroke on the fill).
- `favicon-16.svg` — 16 px: a zoom on the top right of the 32 px icon (the
  owner's idea): the same arc and the two eyes, the steps of the shoulder on
  the pixel grid (3 px steps, a 2 px line; 2 px steps blur into a diagonal),
  the two pixels breaking off in `--kilroy-accent`. A literal crop of the
  32 px icon was tried: its top-right quarter holds only a sliver of arc.

## Open questions

- Which direction(s) to develop (C as the icon + D as the wordmark pair well;
  E is the warmest, but it only reads from 24 px).
- Naming: "Kilroy FP", "Kilroy's guitar factory", "ATS" follow no shared
  pattern. Keep as is, or e.g. Kilroy FP / Kilroy Guitar / Kilroy ATS?
- Amber for the whole family, or one colour per product? And if per product, ATS's colour.
