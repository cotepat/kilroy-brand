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
8. **Projection, par Kilroy** is the new name of Kilroy FP (owner).
9. **The `.ico` and `.png` favicons sit on a graphite tile** (owner):
   `#131518` with light ink, so they show on light and dark tabs.
10. **The master is a clean redraw, at the drawing's line weight** (owner).
    ChatGPT's clean SVG (named shapes, 3 KB) fitted to the drawing in place,
    size and every line width; within 2 px of the drawing along the line,
    nowhere else. ChatGPT's own lines were 12 to 23 % thinner: tested, they
    fade below ~80 px, so the drawing's weight stays. The first potrace trace
    (within 1 px, but one unreadable shape) is archived in
    `explorations/2026-12/logos/`.
11. **The hub is a public GitHub repo** (owner, first private, made public
    the same day): the apps' CI, Docker builds and cloud sessions install it
    with no token, and nothing in it is secret (every app serves its mark
    and favicons anyway). Its commits carry the owner's GitHub noreply
    address.
12. **One colour per product** (owner: "une couleur par produit"). Each app
    has one accent, its product's; amber is KGF's alone. The guide says so
    now. The colours (owner: "oui ça me va"): Kilroy teal `#00c48c`,
    Projection blue `#5ea2ff`, Guitares amber `#f5a524` (KGF decision 163),
    Trading violet `#9f8cff`; their light-mode and ink values are in
    `tokens/tokens.json`.
13. **ATS stays the owner's own tool, never offered** (owner: "il y a trop de
    règles"). It still takes the family's look, mark and favicon.
14. **The names: a word that reads in French and English, then "par
    Kilroy"** (owner). **Guitares, par Kilroy** for KGF (French words read as
    craft in English, and "guitares" is clear to an English reader);
    **Trading, par Kilroy** for ATS, a trading system that may hold several
    algorithms, not one strategy. "Kilroy" carries the trademark: the words
    before it are descriptive. The code names (`kfp`, `kgf`, `ats`, the
    repos) are not renamed for now.

## Proposed, waiting on the owner

- **How the apps pin the hub**: to a tag (`#v0.1.0`), so a change here
  reaches an app only when it upgrades; `dist/` committed, so an app never
  builds the hub. KGF is the first wired this way (2026-12-08).
