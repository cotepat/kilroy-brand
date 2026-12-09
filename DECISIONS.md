# Decisions

Newest first. "Owner" means the owner decided it; "proposed" is waiting on the
owner and is not a rule yet.

## 2026-12-08

1. **The brand hub is this repo** (owner). It holds the mark, the favicons,
   the tokens and the UI style guide shared by the Kilroy apps.
2. **The UI style guide moves here** (owner): `guide/ui-style.md`, KGF's
   `docs/ui-style.md` plus one open note on accents. KGF's copy now points
   here. Edit it here.
3. **The apps take the hub as an npm git dependency** (owner).
4. **The mark is the owner's drawing** (owner): head with a stepped right
   shoulder, oval eyes, the long nose over the wall, the hands gripping it,
   two pixels flying off. In vector, identical to the drawing (owner: "100%
   identique"); see 10.
5. **The word "Kilroy" is set in Geist 700** (owner), letter-spacing
   −0.04 em, under the drawing.
6. **Favicons** (owner): 32 px and up, the drawing cropped to the head and
   hands with a thicker line; 16 px, a close-up of the top right of the
   drawing (arc, eyes, steps, the two pixels). Tried again with the clean
   drawing (the whole face drawn in pixels, with and without hands): the
   owner kept the close-up.
7. **The two pixels share one colour.** In the drawing they were two slightly
   different teals (`#00c886` and `#00b48c`); the hub uses one accent per
   product for both.
8. **Projection, par Kilroy** is the new name of Kilroy FP (owner). "Kilroy's
   Guitar Factory" for KGF; "KTS" (Kilroy Trading System) for ATS if it
   becomes a product. Still open: French names (see below).
9. **The `.ico` and `.png` favicons sit on a graphite tile** (owner):
   `#131518` with light ink, so they show on light and dark tabs.
10. **The master is a clean redraw, at the drawing's line weight** (owner).
    ChatGPT's clean SVG (named shapes, 3 KB) fitted to the drawing in place,
    size and every line width; within 2 px of the drawing along the line,
    nowhere else. ChatGPT's own lines were 12 to 23 % thinner: tested, they
    fade below ~80 px, so the drawing's weight stays. The first potrace trace
    (within 1 px, but one unreadable shape) is archived in
    `explorations/2026-12/logos/`.
11. **The hub is a private GitHub repo** (owner). An app's CI or Docker build
    that installs it needs a token.

## Proposed, waiting on the owner

- **How the apps pin the hub**: to a tag (`#v0.1.0`), so a change here
  reaches an app only when it upgrades; `dist/` committed, so an app never
  builds the hub.
- **One accent per product.** `guide/ui-style.md` says "one accent, amber"
  for every app. The owner leans towards one colour per product, amber then
  being KGF's alone, but is not sure yet. Proposed: Kilroy teal `#00c48c`,
  Projection blue `#5ea2ff`, KGF amber `#f5a524` (KGF decision 163), KTS
  violet `#9f8cff`. Until decided, the guide's rule stands.
- **French names** (Quebec's Charter of the French language). A pattern for
  every product: a French word, then "par Kilroy", as in "Projection, par
  Kilroy". To choose; check each name for conflicts in the Canadian
  trademarks database before adopting it.
