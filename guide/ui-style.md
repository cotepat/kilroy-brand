# UI style

The look and feel shared by all my apps. Derived from the studio's "Night
shift" (KGF decision 163), written to fit any app. An app may add tokens
and pieces of its own; it does not change these. The assistant's voice is
in [voice.md](voice.md).

## Character

Quiet, dense, precise: a workshop tool, not a website. Near-black ground,
one accent, numbers in a mono face, titles in the lettering of a machine's
plate, plain words. Nothing decorates; everything on screen is something you
read or something you act on.

What makes an app ours, in this order: its words; the thing it is about,
shown large (the instrument, the plan, the chart); its numbers; and Kilroy,
where there is nothing else to see.

## Words

- Plain, short, concrete. The domain's own words, settled once and used
  everywhere. Buttons say what they do ("Choose it", "Put back", "Make
  it"), never "OK" or "Submit".
- **A label may be a question** ("Which body?", "A belly cut?"), and the
  app says of itself what is so ("Kept · in this browser", "Nothing left on
  this step"). A sentence is written whole.
- **A tooltip is one short sentence** (under 160 characters): what the
  control does. How a tool
  is used (its keys, what it holds to) is said by the tool once it is on,
  in a line of its own, where it is read while working.
- Lengths stored in mm and money in cents; formatted at display in the
  user's units, so one setting changes every screen.
- **One decimal sign, the point, in both languages**: 6.35 mm, as a plan
  and a machine write it. Money keeps it too, and only turns round with the
  language: $1,234.50 in English, 1 234.50 $ in French (the sign after).
  Thousands are a space apart in French, for any number (12 000 rpm): beside
  a decimal point, a comma would read as the decimal sign. That space is
  the thin one that never breaks (U+202F): in the mono a whole space is a
  digit wide, and "1 200" reads as two numbers.
- Reply in the user's language; English and French both read naturally.
  **A text is put into the user's language whole**, before anything cuts it
  or joins it to another: a sentence half in one language reads worse than
  one left alone. A name (a file's, a product's, what the user wrote) is
  said as it is, **wherever it is shown**: a note of the user's in a
  tooltip is his words too. **A name the app gives** (a shape, a preset it
  comes with) **is said in the language shown wherever it stands**, a name
  the user typed as written wherever it stands: never one in a list and
  the other on its card. **Putting a text into another language has a
  budget**: a text the app has no words for is left as written after a
  set number of tries, never worked on while the page stands still.
  **One text, one translation**: a text has one in the other language,
  wherever it stands; a word that is two things in the other language (a
  body's "Back", « Dos », and a nut's "Its back", « Son arrière ») is two
  texts in the app's.
- **French punctuation is Québec's**: no space before « ? », « ! » and
  « ; », one before a colon (« Quel chevalet? », « Manche : érable »). A
  ratio or a time keeps its colon closed (16:1).
- **A count is a sentence written whole**, one for one and one for many
  ("1 value differs"; "12 values differ, on 5 rows"; "The same as now"
  when there is none): never a number glued to words kept apart, which no
  other language can put in order. What a count already says is not said
  again (one value is on one row). **A count of checks says what they
  are**: "1 check fails" apart from "2 checks to look at", never one word
  for both.
- **A name is a word or two; what it means is a sentence beside it.** An
  answer's name fits its button ("Kerfed"); what choosing it means is said
  once it is chosen, under the control.
- **A thing is said once on a page.** One way to the same place in a
  page's body (a check's way is the check's own, and doesn't count); a
  section is not named as the line or the field it holds ("Thickness"
  over a field "Thickness": the field says where it is measured); a count
  a tab already shows is not said again under the title where rows are
  few. A card's title says what it is: no tag beside it that says nothing
  more ("its placement", "result"); what qualifies a title is a sentence
  under it.
- **Nothing says it is done of what isn't there.** A step or a section
  with nothing to set on this kind of thing says so ("Not yet on an
  acoustic"), never "Nothing left" in the success's green; a note that
  explains something missing comes only when something is.

## Colour

- **Every colour is a token** in one `theme.css`, never typed in a
  component. Use ncSender's names where they exist, so plugin code reads
  the same.
- **Dark by default**, light available (`:root` light, `:root.dark` dark).
- **One accent per app, its product's colour**: amber is Guitares' (KGF);
  each product's is in the brand hub's `tokens/tokens.json`
  (`--kilroy-accent`), and the mark's two pixels take it too. An app has one
  accent, never two.
- **Four states, four treatments, never mixed**:
  - **What is pointed at** is **a veil**: the text's colour at 4 %
    (`--color-hover`), laid over whatever ground is there as a background
    image (`--veil-hover`), never a ground of its own. Less than a tone: a
    row under the pointer never reads as the row that is chosen, and what
    is chosen stays chosen under the pointer. A hover rule never sets a
    background colour, so none has to be undone for what is on.
  - **What is chosen** (a row, an answer, a card, a tab, a chip, a tool that
    is on, a button that stays pressed) is **a tone**: `--color-raise`
    behind, the primary text colour on it. No accent, no line.
  - **What acts** (a primary button, a link that goes somewhere, a switch
    that is on) is **the full accent**, its text in `--color-accent-ink`.
  - **Where the keyboard is** is **a line of the accent**, 2 px,
    `--color-accent-line`. Nothing else wears that line.
- **The accent is never a status and never decoration**: not a heading, not
  a count, not what is merely chosen. (Guitares' amber sits close to a
  warning's orange: an amber line around a row reads as a warning.)
- **The accent once, the rest quiet.** In a list the accent is on the one
  thing that acts, never on each line: an action every line has ("+ Add"
  on a hundred parts) is in the secondary text and takes the accent on the
  line under the pointer or the keyboard. A sentence is never in the
  accent: only the few words that go somewhere are. One item of a menu is
  never in the accent to set it apart; a line over it does that.
- **Status colours**: success green, warning orange, failure red, info
  blue. A status is always **told by a sign too**, never colour alone: one
  sign everywhere it is said, a filled disc in its tone, `✓` ok, `!` to
  look at, `✕` wrong, `i` to know (its letter 600, as a check's). **Red is
  for what is wrong**: what is only still to do (a part to buy, a step to
  decide) is the warning's tone or none.
- **A state said on every line of a list is its dot**: the dot in the
  state's tone (hollow while it is on its way), its words in the text's
  colour. Twenty lines of red words read as twenty errors.
- **A value set elsewhere** (by another part, a rule, a parent) is shown in
  `--color-fixed` on a dashed line: read only, never offered as a field.

| Token | Dark | Light | Use |
|---|---|---|---|
| `--color-bg` | `#0c0d0f` | `#f4f4f2` | page ground, inside fields |
| `--color-surface` | `#131518` | `#ffffff` | panels, rows |
| `--color-surface-muted` | `#1a1d21` | `#ecece9` | cards, secondary buttons, a plate of tools |
| `--color-raise` | `#23272c` | `#e2e2de` | what is chosen; a pressed button |
| `--color-hover` | text at 4 % | text at 4 % | what is pointed at, worn as a veil (`--veil-hover`) |
| `--color-border` | `rgba(255,255,255,.07)` | `rgba(20,20,20,.10)` | between two panels of one tone |
| `--color-border-strong` | `rgba(255,255,255,.13)` | `rgba(20,20,20,.18)` | around a field |
| `--color-text-primary` | `#e8e9eb` | `#17181a` | text |
| `--color-text-soft` | `#b4b9c0` | `#3a3d42` | text read second: a row's detail, a section's words |
| `--color-text-secondary` | `#8e939b` | `#5c6068` | what helps: a label, a hint, a unit, metadata |
| `--color-accent` | `#f5a524` | `#b86e00` | what acts (KGF's; each app its own) |
| `--color-accent-ink` | `#1a1206` | `#ffffff` | text on the accent (likewise) |
| `--color-accent-line` | accent at 55 % | accent at 55 % | the keyboard's focus |
| `--color-success` | `#4ade80` | `#1f8a4c` | ok |
| `--color-warn` | `#ff8a52` | `#c2500f` | warning |
| `--color-danger` | `#ff5d6c` | `#c62f3d` | error, destructive |
| `--color-info` | `#7aa7ff` | `#2f62d8` | information |
| `--color-fixed` | `#a9c4ff` | `#2f62d8` | value set elsewhere |

Tinted backgrounds (hints, check badges) are the status colour mixed at
12–18 % with transparent (`color-mix`), never a new hex.

**Text that is read is primary or soft**; secondary is for what helps. A
screen that is mostly secondary grey has no hierarchy.

**A ground is known to what stands on it.** A chip, a card that is a
choice or a secondary button stands a tone off its ground: muted on a
page, the surface's on a popup or a card that is already muted (one
variable the ground sets, `--chip-ground`; a card sets it for what it
holds), so nothing to press melts into what it lies on.

## Type

- **Geist** for words, **Geist Mono** for numbers (from their npm
  packages, not a CDN). **Every number read on its own or typed is mono**,
  with tabular figures: a value, a measurement, money, a count, a version,
  a table's cell, a field. **A number inside a sentence stays in the text
  face**, and so does a word in a drawing (its figures and their units
  mono, as on the page).
  **In the mono, only the figure and its unit**: a dot between two
  figures, a percent sign after a rate, a word, stand outside it, since
  its space is a digit wide ("5  %", "0°  ·  2.65 mm"). **A figure is
  shown as finely as it is read**: a percent to one decimal, an angle to
  two at most, whatever the data holds, which is kept until another is
  typed. **A figure and its unit never part**: they are one piece on a
  line ("42 g" never ends one line with "42" and starts the next with
  "g"); a unit that is a word ("1 set") stands outside the mono, a unit
  of measure inside it; **in a sentence too**, the space between them
  never breaks. **A name is never cut at its hyphen** ("EL-03/04" wraps
  before it, never after "EL-"): a name's hyphens don't break. **One
  value, one precision on a screen**: a
  value said in a summary, a sheet or a status line is said as its field
  says it ("46.63 mm" in both, never "46.6" beside "46.63"); a weight is
  written one way everywhere (grams under a kilo, kilos to two decimals
  from one), by one formatter.
- **Titles are in Barlow Semi Condensed 600** (`--kilroy-font-title`, from
  `@fontsource/barlow-semi-condensed`): the narrow lettering of a machine's
  plate and of a technical drawing. Titles only: a page's title, the name of
  what is open (a model, a project) in the bar, a section's question, a
  dialog's or a panel's title. Never running text, a label, a button or a
  number.
- **Four sizes, each with its role and its token**; nothing in between (no
  11.5, no 12.5, no 14):

  | Token | Size | Face | Role |
  |---|---|---|---|
  | `--kilroy-text-small` | 12 px | Geist | a label, a hint, a unit, metadata |
  | `--kilroy-text-base` | 13 px | Geist | the text, a value, a button |
  | `--kilroy-text-head` | 18 px | title face | a section's question, the open thing's name, a dialog's title |
  | `--kilroy-text-title` | 28 px | title face | the page's title |

  (A condensed face reads a size smaller: 18 and 28 in the title face stand
  where a regular face would be 15 and 24. A keycap or a badge's figure may
  be 11 px. On a phone a field's text is 16 px: under it, the phone zooms
  in on the field when it is touched.)
- Weights 400, 500, 600; 700 only for a total. A sign's letter, a mark, a
  number are 600.
- **A sentence keeps the measure**: a line of text that is read (a hint, a
  check's sentence, a why, an empty state) is at most 80 characters
  (`--measure: 80ch`), however wide its page. On a wide page the columns
  beside it hold something else, or nothing.
- **A label is plain words**: sentence case, no small capitals, no letter
  spacing, no colon.

## Space and shape

- **Between pieces, an 8 px grid**: sections, cards and a grid's columns
  stand 8, 16, 24 or 32 px apart. Inside a piece (a field, a hint, a row, a
  chip) its padding is its own, set once in `base.css`.
- **Three control heights** (`--kilroy-control-sm`, `-md`, `-lg`): 28 px in
  a toolbar and for a chip; 34 px for a field and a button; 40 px at a
  page's foot and for anything on a phone.
- **Three radii** (`--kilroy-radius-inner`, `-control`, `-card`): 6 px
  inside a control (a segment's answer, a tool on its plate); 8 px for a
  control and a row; 12 px for a card, a panel, a popup. Full round for
  chips and switches.
- A size, a height or a radius is a token, as a colour is. **An app may
  name its tokens its own way** (the studio's `--radius-small` and
  `--radius-medium` for `-control` and `-card`), set once in its
  `theme.css` from the hub's values.
- **Depth by tone, not shadow**: bg → surface → surface-muted → raise. A
  shadow only on what floats (a popup, a dialog, a menu, a frosted bar
  over a view), and a shadow is a token (`--shadow-elevated`; an app may
  have one more for what floats highest), never typed.
- **A line is earned.** It goes around a field one types in, and between
  two panels of the same tone. Nothing else has an outline: a group of
  buttons is a plate of one tone; a name that opens a menu is text with its
  chevron; a secondary button is a tone.

## Pages

How a page is put together, whatever it is about.

- **A page reads from top to bottom, one thing after the other**: its
  title (often the question it answers), what waits there, the few values
  that matter most, then a line for each thing it holds, then its foot.
  What is set once starts folded, saying what it holds.
- **A value is one cell**: a line of words over a control of one height,
  on a grid whose columns have a least width. The controls of a line of
  cells stand on one line, so a label that takes two lines pushes its
  neighbours' down to its foot. Nothing tall stands among them.
- **Nothing sits alone on a line that could hold more.** A card, a picture
  or a question that takes one cell of a wide grid has what goes with it
  beside it: a page two-thirds empty beside one card is laid out wrong.
- **One grid for a page.** Its cells, a row's values and its cards stand on
  the same columns (in the studio 320 px at least, 32 px apart): a card's
  edge is a cell's edge, never a second grid a few pixels off the first.
- **A page lays itself out in the width it is given**, not the window's:
  the same page is a wide page, a narrow column beside something else, and
  a phone's screen. In a narrow place, words that repeat what stands beside
  them give way to their sign (an arrow, an icon) and are kept for a screen
  reader. **So does a popup**: it asks its own width (a container query),
  never the window's; in a narrow column it covers the column from its
  top, with one head, and its cards are two a row before they are one.
- **Columns are filled by section.** On a wide page a section stays whole
  in its column, and its title is never left alone at a column's foot;
  three short sections stand side by side, not one after the other down a
  page two-thirds empty.
- **What isn't there is one line.** The things of a list that hold nothing
  here (a layer with nothing drawn, a part not used) are one line that
  names them, opened on a click; what is in use, open or just pointed at
  is always in sight. A pane with nothing chosen says so only when there
  is something to choose.
- **A page keeps its place when its layout changes** (two columns to
  three, a window made narrow, a phone turned): what was last touched, if
  it is in sight, else what is read at the page's top, is where it was
  once the layout has settled. **Another thing opened keeps the kind of
  place**: the same step of the next model, not a row only the first one
  had.
- **A split that can be dragged has a grip**, and keeps where it was put
  in this browser; what is on either side fits itself again.
- **What must stay in sight is part of the page**: its foot, a find field
  over a long list, a section's title. **Nothing floats over a page's
  content**: a button laid over a corner covers something sooner or later.
  A way that is only needed once the page is scrolled goes into the foot.
  A message that comes and goes (what was just done, with its Undo) has
  room kept for it under the list: a list's last lines are never read
  under it.
- **What is pinned has a budget**: one line saying where one is, a
  section's title, the foot. A page's head (its title, its answer, its
  buttons, what waits) scrolls away with the page; once its title has
  gone, a 40 px line holds the name and the state, and a click on it goes
  back to the top. A head pinned whole took a third of a narrow column.
  The same in a popup: what is held at its foot leaves a whole row of what
  is chosen among in sight, or goes beside it.
- **What waits at a page's head stays short.** One or two checks are said
  on two lines each; from three, each is one line (its sign, its name, the
  start of its sentence where there is room, its way), opened as any
  other: the page under them is what one came for.
- **What gives way first is said**, never left to the box the browser
  squeezes. On a line with a name and a detail, the detail is cut before
  the name loses a letter. A menu whose answer doesn't fit its line says
  it whole under it. What is chosen is never read only in part. **It is
  measured, not counted**: whether a line fits depends on the column, the
  language and the words, so the page lays the line out and looks. At a
  page's foot the buttons keep their words' width and never shrink; when
  they pass the column, Back becomes its arrow (its name kept for a
  screen reader), then the second button its short word ("Skip for now",
  "Skip"); the primary one is never touched. A placeholder too long for
  its field ends with its dots.
- **A list opens on what is chosen, whole.** A menu's list is a whole
  number of lines high and opens scrolled by whole lines so the chosen
  item shows entire, never cut at the list's foot. A list opened on one
  of its items scrolls itself, never the page around it.
- **What scrolls says so at its edge.** A bar wider than its screen fades
  out on the side where more of it is; a status line that can't hold its
  words lets its labels go before its figures, measured, the labels kept
  for a screen reader. A row's tools that come with the pointer (its
  target, its eye) come with the keyboard's focus too, and stand always
  on the chosen row where there is no pointer (a phone, a touch screen),
  never cutting the chosen row's words at a desk.
- **A separator never starts a line.** A line of items between dots that
  wraps breaks before an item, never leaving « · » at a line's start:
  each dot is drawn in its item's own left padding and the line's start
  is clipped.
- **The shell doesn't move.** The page under the bars never bounces past
  its ends (`overscroll-behavior: none`, on every device). A state that
  comes and goes on a bar (changed, a trial) stands after the field, so
  the field keeps its place. What is pressed doesn't move while what is
  around it fills in: buttons before a list that grows, never after it.
- **What a page does is at its foot, in sight** however long the page is:
  the line saying what will be made, the way out, then the one primary
  button, last. **What it still wants is said plainly, and becomes a
  warning only after a try**: the button stays pressable once the rest is
  chosen, and pressed with something missing it goes to it (the name's
  field takes the focus) and the sentence turns to a warning. Nothing
  warns a page that was only just opened.
- **A step with nothing to set yet is walked past.** In a list of steps
  one goes through, a step that holds nothing for this kind of thing stays
  in the list, dimmed, saying so; Back and Next go by it, never through an
  empty page.
- **The details of what is selected follow the list.** A pane that says
  everything about the one selected shows what is selected in the list in
  sight, never something left from another list. Its commands are one
  said loud, one more beside it, and "⋯" for the rest: the same menu the
  thing has in the list. What is open says so ("Open now") and offers no
  Open.

## Pieces

Shared pieces live in one `base.css`; a component's own style only lays
them out.

- **Button**: primary is the accent with accent-ink text; secondary is a
  tone with no outline, the tone its ground asks (`--chip-ground`:
  surface-muted on a page, the surface's on a card or a popup that is
  muted already); one that stays pressed is raise.
  One primary per area. Under the pointer a quiet button takes the veil
  (a primary one brightens a little); disabled is 45 % opacity. A
  button at work shows the two pixels (below), not a wheel.
- **Words that act** are one of three, drawn once in `base.css`:
  - **a way**: words that go somewhere, in the accent, their sign last
    (`→` another page, `↓` lower on this one; `›` at a line's end says it
    opens here). What they are about is said before them in the hint's
    colour: "It sets the strings' spacing", then "The fit →";
  - **a word that shows more of the same, here** ("More", "Show all"): the
    soft text, weight 500;
  - **a command among others** ("Rename", "Duplicate"): a button, a tone.
  A way and a word take a line under the pointer, none at rest. No bare
  word is a command, and no component draws a link of its own.
  **One sign at a line's end**: a line with a way ends with the way's
  arrow, a line that only opens with its caret, never both. **What a
  press does to the card it is on** ("Preview" on a proposal that is one
  button) is drawn as a quiet button on the card, not as the accent's
  text: it goes nowhere.
- **Field**: a well, the page's ground with a strong line, 34 px tall;
  focus is the accent's line. **Its unit is in the well, straight after
  the value**, in secondary text and the value's face ("6.35 mm" reads as
  one thing, however wide the well); what the value is exactly in the
  other unit follows in grey when the well has room for it whole ("25.4 mm
  = 1 in"), else it stays beside the label. Money's sign is where the
  language writes it: before the value in English, after it in French
  ("12.50 $"). A short well in a list of settings has its unit at its end.
  The unit is not read twice by a screen reader: the label names it. An
  empty field's placeholder is the value it stands for, faint, with its
  unit. **Under a field, a short sentence says what it is; an explanation
  waits behind "Why"**: a long one (over 90 characters, two lines and more
  in a narrow column) is shown while the page still asks to be decided, or
  once its Why is open, so a page already decided reads short.
- **Segmented control** for 2–5 exclusive answers that fit on one row: its
  ground is the page's, with no line; the answer chosen is raise. Answers
  that would wrap are cards. An answer is a word or two; the sentence
  that says what the chosen one means stands under the segment, at the
  measure. A segment is as wide as its answers, at the left of its cell,
  never stretched across it. **Tabs** are drawn the same. **A question
  of two short answers is one line in a column** (yes or no, bolt-on or
  set): the question in the text's own weight, its answers at the line's
  end, the same wherever such a question stands on the page; **what an
  answer opens comes under it, indented under a rule**, so it reads as
  the answer's and not the page's. On a wide page laid out in cells a
  question stands over its answers as a field's name over its well, what
  it opens in the cells beside it.
- **Cards (picks)** for more answers, or when each needs a picture or a
  line of description; a card is a tone off its ground, with no outline;
  the one chosen is raise. **Switch** for what is on
  or off, always one row with its label; on, it is the accent. Which of
  them a question takes is in "Which control", below.
- **A chosen card with a picture carries a mark** as well as the tone (a ✓
  on a round of the text's colour, at its corner): a tone alone is lost on
  a picture.
- **A picture shows the thing at a size it can be read.** A thing far
  longer than it is thick (a rod, a strip) whole in a small picture is a
  hairline: it is pictured by an end, the one that holds more, the rest
  running out of the picture. **A picture is a drawing, never a block of
  colour**: lines a hair apart (a carved top's contour lines) are a few
  of them on a small picture, evenly taken. Sentences on cards two or
  three a row are never cut: fewer cards a row.
- **An icon is from a known set, unchanged, or the word.** One set's grid
  and line for the whole app (Lucide's 24 px, 2 px rounded), drawn in the
  text's colour; where no icon says the thing at a glance, its word.
  **Never an emoji**: each system draws it its own way, in its own
  colours, and in none of the app's. A sign of the text itself (✓, ✕, →)
  is a letter.
- **A find field finds what is shown.** Every word typed is looked for in
  the text as the page shows it, in the language shown, capitals and
  accents aside (« meca » finds « Mécaniques »), and still in the name as
  the other language writes it, for who knows a thing by that name. Every
  find field of an app reads through one helper; none matches a text its
  own way.
- **A long list in a popup** (more than a dozen): a find field first, the
  popup's width, any filter (the makers' chips) under it; it stays in
  sight while the list scrolls and looks in every word a card shows; the
  popup opens on the one chosen, in sight; Escape empties the field first,
  then closes. What is chosen about the chosen one (its finish, its
  material) is held at the popup's foot, in sight too.
- **Names laid over a drawing** (the parts named on a 3D view, a chart's
  marks) are as wide as they are said in the language shown, step aside
  for one another, and stay whole inside the drawing's frame; what is out
  of the frame is not named at its edge.
- **A word in a drawing is never under 9 px on the screen.** A drawing is
  laid out in its own units and scaled to its place: in a narrow column
  its words shrink with it. Under the width where they would be 9 px, the
  drawing keeps its picture and its words and numbers are written under
  it as text (a legend, each with the sign it has in the drawing; numbers
  in a small table in the drawing's order), where they wrap, never
  collide, and read in any language.
- **Chip**: round, 12 px, 600; chosen, it is raise.
- **A box to tick** is drawn as a field is (a 16 px well; ticked, the
  accent with a check), never left to the browser.
- **The top bar** is a line of text with one well in it, the search: the
  places, the open thing's name and its version are text, what is current a
  tone. At the well's left, where one is (the place, the open thing, its
  version); at its right, the state of the work and what is done with it
  (changed, save, undo, where it is kept).
- **Table**: dense, header in secondary 12 px over a strong line, rows on
  quiet lines, numbers right-aligned and mono, group rows in soft text.
  In a column that holds numbers and words alike, each value is judged by
  what it reads as: "50.2 mm" is mono, "Walnut" and a count said in words
  are not. A table's head is one line (its title, its find field, how
  many, the way out); its filters scroll with it.
- **What takes something away on every line of a list** (a version's
  Delete) is plain grey, and takes the danger's colour under the pointer
  or the keyboard: red is for what is wrong, and a column of red reads as
  a column of faults. The one command that takes the whole thing away,
  last and apart in a menu, may be red at rest.
- **A line of a list says one thing to do; the rest is behind "⋯"**, the
  same menu a card has, a line that can't be done saying why: three or
  four buttons on every line down a column are a wall of them. **On a
  phone a screen's head is two rows at most before what it lists**: its
  title, Close and the one said loud; then the search, the order and "⋯".
- **An error is said where the thing was done**: a file refused, in the
  place it was dropped; a value refused, under its field.
- **Hint**: a tinted block for info, warning, or failure, its sign
  ("Colour") on its first line. `base.css` draws it for every hint, so
  none tells its status by its tint alone. A status said anywhere else (a
  sentence in a popover, a flag on a table's line) carries the same sign
  before its words; a note that is only read, inside a card, is plain
  text, not a block in a block.
- **A check's line**: its sign, its name, its sentence, and the way to its
  place at the end. Shut, two lines at most; opened, the whole of it. A
  check alone is never one line cut after a few words: the sentence is the
  check (three or more at a page's head are a line each: "Pages"). **Its
  sign is the status's** ("Colour"), everywhere it is said: on the page,
  on a card, in a review, in the list of all of them.
- **A ring of progress says one thing**: how much is done, green once
  nothing is left. No second code in it (a check's colour, a badge); what
  else is true of the step is said beside it, by its own sign.
- **A setting is a row**: its name and a line saying what it does on the
  left, its control on the right. An app's settings are one dialog. **The
  controls of a page share one right edge**, on every tab: what stands
  beside a control only sometimes (the way back to a default) stands
  before it and holds no room when it isn't there.
- **Dialog**: what asks before anything else goes on (settings, a
  confirmation, an import). Over a 45 % black veil, elevated, near the
  top, one clear way out (Escape, Back, a click outside).
- **The shared popup of choices** has no veil: it opens beside what it
  changes, which stays in sight and is seen changing; Escape or its cross
  shuts it.

## Which control

The same kind of question takes the same control, in every app.

| What is asked | Its control |
| --- | --- |
| Yes or no, asked as a question ("A pickguard?") | A segment, No then Yes: it reads as its neighbours with three answers do |
| On or off, said as a statement or a setting ("Fanned frets", "Trackpad mode") | A switch on its row: the name on the left with a line saying what on does, the switch on the right |
| 2 to 5 answers that fit on one row | A segment |
| 2 to 4 answers that each want a sentence | A segment of their names, the chosen one's sentence under it |
| More answers that each want a sentence, a choice of the thing itself (a string set's kind) | The same: their names as wide as the line allows, cards where they don't hold on one, the chosen one's sentence under them; never the browser's menu |
| One answer only, here (nothing else can be chosen) | Said, not asked: its name and its sentence, nothing to press |
| More answers, or each wants a picture or a line of words | Cards; many of them, the shared popup, opened by a line |
| One name among plain names, in a dense form or a table's filter (a category, a store, a unit) | The browser's own menu, drawn as a field |
| Several things of a list, each taken or left, nothing done until a button is pressed | Boxes to tick; on a bar, behind one button that says how many are ticked ("What they hold · 7 of 9"), never a row of chips that wraps |
| A number, a length, a name | A field, its unit in it, after the value |
| Something done, not chosen | A button that says what it does |

- Never an Off | On segment, never a switch under a question. No comes
  before Yes, whichever is the usual answer.
- **The browser's own menu is for plain names only.** A choice that makes
  the thing itself (a shape, a part, a material) shows what is chosen: a
  segment, cards or the popup. On a phone the menu is the phone's own
  picker, which is why it is kept. Its closed line can't wrap: an answer
  that doesn't fit is said whole under it.
- A box to tick never acts at once (that is a switch), and is never alone
  for a yes or no (that is a segment or a switch).

## Kilroy in the interface

The mark is a man looking over a line, and an interface is made of lines.
He does two things, and no more.

**He looks**, where there is nothing else to see, always over a real line
of the screen:

- an empty state: an empty list, a card with no picture;
- nothing left to fix: a review where everything holds;
- a long wait (an export, a render, more than a few seconds): he sits on
  the progress line, where the work has got to;
- a threshold (sign-in, not found, offline): over the card's top edge.

**He signs**, as "Kilroy was here":

- the title block of what an app prints (a plan, a report);
- one hidden place per app, found only by looking. In Guitares: the neck
  pocket of the 3D model, seen when the neck is hidden. In the model only:
  nothing is engraved on an instrument.

**His two pixels alone**, where he would be too much
(`logos/<id>/pixels.svg`, its two squares classed `a` and `b`):

- blinking in turn, something is at work: a busy button, a panel loading.
  They stand where a spinning wheel would, and where a count is still
  being worked out, never its zero ("✓ 0" while the checks run);
- still, something changed and is not saved as a version yet;
- in the assistant's panel they are its presence ([voice.md](voice.md)).

**So that it is never too much:**

- One pose, one drawing: no moods, no costumes, no expressions. A mark, not
  a mascot.
- The drawing never speaks: no bubble, no tip, no "Oops". The app's words
  stay the app's; the voice has one place, the assistant's panel.
- Always over a real line of the screen, never floating.
- One per screen, besides the bar's mark.
- Never on the working path: a tree, fields, tools, checks.
- He never moves. Only the pixels do, and they stop when the system asks
  for reduced motion.

**To draw him**: `logos/<id>/icon.svg` at 48 to 64 px, in the secondary
text colour, his pixels in the accent. His wall crosses the drawing at
66.4 % of its height and is 6.6 % of its width thick: the line he looks
over continues it at that height and thickness, to the left and to the
right of the drawing, never behind it (the hands are open shapes).

## Behaviour

- **One value, one place.** Each value is edited in exactly one spot;
  anywhere else it is a read-out with a way to go to its place.
- **What is set elsewhere is shown, never offered.** Say what set it.
- **Choices open in one shared popup**, the same for every kind of thing:
  a line (picture, name, detail) opens it. No per-screen dropdown styles.
- **Try before you choose.** Hovering or clicking a choice previews it;
  "Choose it" keeps it, Back or Escape lets it go. A preview writes
  nothing and leaves no undo entry. What choosing it would change is said
  beside the choices in a wide popup, at its foot in a narrow one (there
  a line each from three), its two buttons over that list; the choices
  keep a whole row in sight.
- **Every change goes through the store**: undoable, listed, and a change
  that changes nothing is none.
- **Problems are said where they are**: a check's sign beside the item it
  concerns, its sentence under the item's name, and a list of what is
  still open. **A figure that leaves something out says so where it is
  shown**: a total short of a piece (a weight whose body has no density)
  carries the warning's sign beside the figure, not only in the panel
  behind it. **Something still at work is the two pixels**, never a bare
  "…".
- **Go to** (⌘K or `/`) finds any value, item or check by name.
- **Keyboard first** for frequent moves; every shortcut also has a visible
  control. **Escape shuts one thing at a time**, the innermost first: a
  menu, then the card it came from, then the screen.
- Fast feedback over spinners: show a rough result at once, the exact one
  when ready.
- **A view framed stays framed when its window changes size**: a drawing
  or a 3D view the app framed is framed again in the room it now has,
  until the user moves it himself; then it is his.
- Long panels get a strip of their section names; a section's title stays
  pinned while it is read.

## Exceptions

Where an app has a good reason to differ, these are allowed; anything else
follows the rules above.

- **A drawing sheet** (a plan, a sketch, a technical drawing) may stay dark
  in both themes, so light lines read the same everywhere. Its colours are
  a set of `--sheet-*` tokens of its own, still never typed in a component.
- **Colours that depict a thing** (a wood, a finish, a material, a photo)
  come from the data, not the tokens: they show what something looks like,
  not the interface.
- **The app's mark** (its logo in the top bar) may use the accent.

## Checking

Judge every screen in both themes and in each language, in a headless
screenshot, at the sizes it is used: the wide page and the narrowest column
it is given day to day. Look for: a sentence cut after a few words; a thing
alone on a line that could hold more; a button floating over something; a
list that opens with what is chosen out of sight; a text half in another
language; a colour typed outside the tokens; a number not in
mono; the accent on something that doesn't act; a line of the accent on
what is only chosen; an outline on what is not a field; a size, a height or
a radius off the scale; a title not in the title face; a wheel that spins;
a status told by colour alone; Kilroy beside something to read or to do;
a hover that looks chosen; a line of text longer than the measure; the
accent down every line of a list, or a whole sentence in it; red on what
is only to do; a word in a drawing too small to read; more than one line
pinned over a page, or a popup's foot that leaves a strip to what is
chosen among; a name cut while a detail beside it is whole; a menu's
answer cut by its box; something that jumps when a state appears; a link
or a tick box drawn by a component, not by `base.css`; two grids on one
page; a button or a card the tone of its ground; a count glued from
pieces, or a sentence half translated; a question with one answer; an
answer's sentence inside its button; a row of chips that wraps on a bar; a
section's title alone at a column's foot; a page that loses its place when
its layout changes; Escape that shuts everything at once; a unit outside
its field, or a page's width away from its number; a find field that
doesn't find a word on the screen; a popup laid out by the window's width;
a warning on a page nobody has tried yet; Next that leads through an empty
page; a column of red words; an error said far from what caused it; a
note of the user's put into another language; a view cut by its window;
a line that starts with a separator; two signs at a line's end; the same
way twice on a page, or a section named as the field it holds; one kind
of question laid out two ways on a page; a button's name cut at a page's
foot; thousands a digit apart in the mono, a dot or a percent sign in it,
a rate with four decimals; an emoji; a hairline in a picture; a total
that leaves a part out unsaid; controls that end at different edges down
a settings page; three buttons on every line of a list; one name said
two ways in two places; a hint without its sign; a figure parted from its
unit in a sentence, or a name cut at its hyphen; a count of checks that
doesn't say whether they fail; a zero for what is still being counted;
one text translated two ways; a drawing's words in the mono; a block of
colour where a picture's lines would be.
