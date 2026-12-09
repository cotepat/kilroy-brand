# UI style

The look and feel shared by all my apps. Derived from the studio's
"Night shift" (KGF decision 163), written to fit any app. An app may add tokens
and pieces of its own; it does not change these.

## Character

Quiet, dense, precise: a workshop tool, not a website. Near-black ground,
one warm accent, numbers in a mono face, plain words. Nothing decorates;
everything on screen is something you read or something you act on.

## Colour

- **Every colour is a token** in one `theme.css`, never typed in a
  component. Use ncSender's names where they exist, so plugin code reads
  the same.
- **Dark by default**, light available (`:root` light, `:root.dark` dark).
- **One accent, amber.** It is for **what acts**: a primary button, a chip
  or toggle that is on, a focus ring. Never for decoration or headings.
  > **Open (2026-12-08, brand hub):** one accent for every app, or one per
  > product (KGF amber, Projection blue, KTS violet: proposals in
  > `tokens/tokens.json`)? The mark's two pixels take the product's colour
  > either way. Until decided, this rule stands.
- **What is selected** (a row, an answer, a card, an open line) is a
  **wash and a line of the accent**: `--color-accent-soft` behind,
  `--color-accent-line` around. Not the full accent.
- **Status colours**: success green, warning orange, failure red, info
  blue. A status is always **told by a sign too** (`✓ ! ✕`), never colour
  alone.
- **A value set elsewhere** (by another part, a rule, a parent) is shown in
  `--color-fixed` on a dashed line: read only, never offered as a field.

| Token | Dark | Light | Use |
|---|---|---|---|
| `--color-bg` | `#0c0d0f` | `#f4f4f2` | page ground, inside fields |
| `--color-surface` | `#131518` | `#ffffff` | panels, rows |
| `--color-surface-muted` | `#1a1d21` | `#ecece9` | cards, secondary buttons |
| `--color-raise` | `#23272c` | `#e2e2de` | hover, pressed, active tab |
| `--color-border` | `rgba(255,255,255,.07)` | `rgba(20,20,20,.10)` | quiet divider |
| `--color-border-strong` | `rgba(255,255,255,.13)` | `rgba(20,20,20,.18)` | a line that must show |
| `--color-text-primary` | `#e8e9eb` | `#17181a` | text |
| `--color-text-soft` | `#b4b9c0` | `#3a3d42` | labels, section titles |
| `--color-text-secondary` | `#8e939b` | `#5c6068` | hints, units, metadata |
| `--color-accent` | `#f5a524` | `#b86e00` | what acts |
| `--color-accent-ink` | `#1a1206` | `#ffffff` | text on the accent |
| `--color-accent-soft` | accent at 12 % | accent at 12 % | selected: wash |
| `--color-accent-line` | accent at 55 % | accent at 55 % | selected: line, focus |
| `--color-success` | `#4ade80` | `#1f8a4c` | ok |
| `--color-warn` | `#ff8a52` | `#c2500f` | warning |
| `--color-danger` | `#ff5d6c` | `#c62f3d` | error, destructive |
| `--color-info` | `#7aa7ff` | `#2f62d8` | information |
| `--color-fixed` | `#a9c4ff` | `#2f62d8` | value set elsewhere |

Tinted backgrounds (hints, check badges) are the status colour mixed at
12–18 % with transparent (`color-mix`), never a new hex.

## Type

- **Geist** for words, **Geist Mono** for numbers (from their npm
  packages, not a CDN). Every number a user reads or types is mono with
  tabular figures: values, measurements, money, counts, versions.
- Base 14 px. Labels and small text 12 px, hints 11–12 px, page title
  26 px / 600 / −0.02 em. Weights 400, 500, 600; 700 only for a total.
- **A label is plain words**: sentence case, no small capitals, no letter
  spacing, no colon.

## Space and shape

- Spacing on an 8 px grid: 8, 16, 24, 32 (4 and 12 inside dense pieces).
- Radius 8 px for controls and rows, 12 px for cards and panels, full
  round for chips and toggles.
- **Depth by tone, not shadow**: bg → surface → surface-muted → raise. A
  shadow (`--shadow-elevated`) only on what floats: popups, dialogs, menus.
- Panels have no borders of their own; a line separates only where tone
  can't.

## Pieces

Shared pieces live in one `base.css`; a component's own style only lays
them out.

- **Button**: primary is the accent with accent-ink text; secondary is
  surface-muted; ghost is a strong outline. One primary per area. Hover
  brightens slightly; disabled is 45 % opacity.
- **Field**: a well, the page's ground with a strong line, 34 px tall;
  focus is a 2 px accent-line ring. Units sit outside, in secondary text.
  An empty field's placeholder is the value it stands for, faint.
- **Segmented control** for 2–5 exclusive answers; **cards (picks)** for
  more, or when each answer needs a picture or a line of description;
  **toggle** for yes or no, always one row with its label.
- **Chip**: round, 12 px, 600. On = accent (an action filter) or
  wash-and-line (a chosen option).
- **Table**: dense, header in secondary 12 px over a strong line, rows on
  quiet lines, numbers right-aligned and mono, group rows in soft text.
- **Hint**: a tinted block for info, warning, or failure, with its sign.
- **Dialog / popup**: over a 45 % black veil, elevated, near the top, one
  clear way out (Escape, Back, a click outside).

## Behaviour

- **One value, one place.** Each value is edited in exactly one spot;
  anywhere else it is a read-out with a way to go to its place.
- **What is set elsewhere is shown, never offered.** Say what set it.
- **Choices open in one shared popup**, the same for every kind of thing:
  a line (picture, name, detail) opens it. No per-screen dropdown styles.
- **Try before you choose.** Hovering or clicking a choice previews it;
  "Choose it" keeps it, Back or Escape lets it go. A preview writes
  nothing and leaves no undo entry.
- **Every change goes through the store**: undoable, listed, and a change
  that changes nothing is none.
- **Problems are said where they are**: a check's sign beside the item it
  concerns, its sentence under the item's name, and a list of what is
  still open.
- **Go to** (⌘K or `/`) finds any value, item or check by name.
- **Keyboard first** for frequent moves; every shortcut also has a visible
  control.
- Fast feedback over spinners: show a rough result at once, the exact one
  when ready.
- Long panels get a strip of their section names; a section's title stays
  pinned while it is read.

## Words

- Plain, short, concrete. The domain's own words, settled once and used
  everywhere. Buttons say what they do ("Choose it", "Put back"), never
  "OK" or "Submit".
- Lengths stored in mm and money in cents; formatted at display in the
  user's units, so one setting changes every screen.
- Reply in the user's language; English and French both read naturally.

## Exceptions

Where an app has a good reason to differ, these are allowed; anything else
follows the rules above.

- **A number inside a sentence** stays in the text face; mono is for
  values read out on their own (a value, a stat, a table cell) and for
  fields.
- **A drawing sheet** (a plan, a sketch, a technical drawing) may stay dark
  in both themes, so light lines read the same everywhere. Its colours are
  a set of `--sheet-*` tokens of its own, still never typed in a component.
- **Colours that depict a thing** (a wood, a finish, a material, a photo)
  come from the data, not the tokens: they show what something looks like,
  not the interface.
- **The app's mark** (its logo in the top bar) may use the accent.

## Checking

Judge every screen in both themes, in a headless screenshot, at the size
it is used. Look for: a colour typed outside the tokens, a number not in
mono, the full accent on something that doesn't act, a status told by
colour alone.
