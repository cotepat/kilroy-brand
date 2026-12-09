# Kilroy brand hub

The one source for the Kilroy look: the mark, the favicons, the colours, the
type and the UI style guide. It is shared by Projection, par Kilroy (formerly Kilroy FP), Guitares, par
Kilroy (formerly Kilroy's Guitar Factory, KGF), Trading, par Kilroy (ATS, the
sp500 project, the owner's own) and MaisonLat, which follows the guide. The
ids in `dist/` (`kfp`, `kgf`, `ats`) are code names and stay.

Open `hub/index.html` in a browser (after `npm install`) to see all of it.
What was decided, and what is still open, is in [DECISIONS.md](DECISIONS.md).

## What is here

```
guide/ui-style.md       the UI style guide (moved here from KGF, 2026-12-08)
tokens/tokens.json      colours, type, radii, spacing, each product's colour
logos/master/           the mark: the owner's drawing in clean vector
                        (kilroy-dessin.svg) and the drawing itself (kilroy-source.png)
logos/favicon/          the favicon drawings: favicon-16.svg, favicon-32.svg
scripts/build.mjs       builds dist/ and hub/index.html from the files above
dist/                   what the apps use (generated, committed)
hub/index.html          the hub's page (generated)
explorations/2026-12/   the first logo search, archived
```

Edit the sources (`guide/`, `tokens/`, `logos/`), then run `npm run build`
and commit `dist/` with them. Never edit `dist/` or `hub/` by hand.

## What `dist/` holds

- `kilroy.css`: the neutral colours, type, radii and spacing as `--kilroy-*`
  variables. Light on `:root`, dark on `:root.dark` or `:root[data-theme="dark"]`.
- `products/<id>.css`: `--kilroy-accent`, `--kilroy-accent-ink` (text on
  it), `--kilroy-accent-soft` and `--kilroy-accent-line` (what is selected: a
  wash and a line of it) for one product (`kilroy`, `kfp`, `kgf`, `ats`).
- `tokens.json`, `tokens.mjs`: the same values for scripts.
- `logos/<id>/`: `mark.svg` and `lockup.svg` (the drawing with "Kilroy" under
  it) in `currentColor` with the product's colour on the two pixels, plus
  `-on-dark` and `-on-light` versions with the colours set, for places where
  CSS can't reach (an `<img>`, a document). `icon.svg` is the small mark for an app's
  own bar (24 to 48 px): the head and hands with a thicker line, as the 32 px
  favicon, in `currentColor` with no tile. The word "Kilroy" is Geist 700
  turned into outlines: the files need no font.
- `favicons/<id>/`: `favicon.ico` (16, 32 and 48 px), `favicon-16.png`,
  `favicon-32.png`, `favicon.svg` (follows the browser's light or dark mode),
  `apple-touch-icon.png`, `icon-192.png` and `icon-512.png` for a web
  manifest (`manifest-icons.json`).

## In an app

```sh
npm install github:cotepat/kilroy-brand#v0.1.2
```

```css
@import "@kilroy/brand/kilroy.css";
@import "@kilroy/brand/products/kgf.css";
```

The app maps the `--kilroy-*` variables to its own token names; it keeps its
own tokens on top. Copy `dist/favicons/<id>/` into the app's `public/`:

```html
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

Don't add `favicon.svg` to the page's `<link>`s: a browser that sees it uses it
at every size, and in a 16 px tab it would show the 32 px drawing instead of
the 16 px close-up that the `.ico` holds. Keep it for places that show the
icon at 32 px or more.

Pin a tag (`#v0.1.2`), not a branch, so that a change here reaches an app only
when the app upgrades (proposed).

## The mark

The drawing is the owner's. `kilroy-dessin.svg` redraws it in clean shapes
(head, wall, eyes, nose, hands), each fitted to the PNG in place, size and line
width: the two differ only along the edges of the line, by 2 px at most on a
788 px wide drawing. The line is one colour; only the two pixels flying off
take the product's colour. To thicken the line (as the favicons do), add the
same amount to every `stroke-width` of the `ink` group.

At small sizes the drawing changes, by design:

- **32 px and up**: the drawing cropped to the head and hands, its line
  thickened.
- **16 px**: a close-up of the top right of the drawing (the arc of the head,
  the eyes, the steps of the shoulder, the two pixels), drawn on the pixel grid.

The `.ico` and `.png` favicons sit on a graphite tile (`#131518`) with light
ink, so they show on light tabs and dark ones. `favicon.svg` (the 32 px
drawing only) has no tile and switches its colours with the browser's mode.
