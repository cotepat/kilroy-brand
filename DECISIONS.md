# Decisions

Newest day first; within a day, the passes in the order they came. "Owner"
means the owner decided it; "proposed" is waiting on the owner and is not a
rule yet.

## 2026-12-12

After an eighth pass on the studio's UI (KGF decision 630), the guide read
against the studio's docs and code, rule by rule (KGF decision 633; the
owner, on the list: "Tout"). Fourteen points: rules the studio built and the
guide lacked, rules the guide said two or three ways, figures one said and
the other didn't, and this file's own slips. Written from the studio as it
is, by Claude on the owner's word; his to confirm on seeing them (v0.6.0).

71. **What the eighth pass built is for every app**: one text has one
    translation, a word that is two things in the other language being two
    texts; a figure and its unit never part in a sentence either; a name is
    never cut at its hyphen; a count of checks says what they are ("1
    check fails", "2 checks to look at"); a count still being worked out
    shows the two pixels, never its zero; a drawing's words are in the text
    face; a small picture is a drawing, never a block of colour.
72. **A status's signs are said once**, in "Colour": a filled disc in its
    tone, `✓` ok, `!` to look at, `✕` wrong, `i` to know; a hint and a
    check's line point there. They were given three ways (`✓ ! ✕`, "its
    sign", `! ✕ i`). **A hint's sign is drawn by `base.css`**, so none
    tells its status by its tint alone (the studio had 79 warnings and
    failures without one). A sign's letter is 600, as the check's disc;
    700 stays a total's.
73. **A rule written twice is written once**: a number in a sentence
    stays in the text face is said in "Type" with the rule it qualifies,
    no longer as an exception; a state on a line of a list is its dot
    ("Colour"), the piece "A state on a line" (a chip with its dot) gone,
    which said it another way.
74. **What the studio holds, said as it holds**: the 8 px grid is between
    pieces, a piece's padding its own (no app's pieces were on the grid
    inside); a shadow is a token on what floats, an app having one more
    for what floats highest (the guide named one; the studio has two); an
    app may name its tokens its own way, set once from the hub's values
    (the studio's radii).
75. **Figures the studio holds, given**: a tooltip under 160 characters; a
    field's explanation behind "Why" from 90 characters; a field's text
    16 px on a phone (KGF decision 175: under it, the phone zooms in).
76. **This file put right**: row 27 credited the hover's tone to 16 (it
    was KGF decision 572) and names `--veil-hover` beside `--color-hover`;
    the fourth pass's rows (36 to 44) stood under the fifth's head, after
    it, and the 2026-12-11 passes now come in the order they came.

## 2026-12-11

After a fresh pass on the studio's UI (KGF decisions 587 and 588; the
owner: "on veut un UI super slick et fonctionnel et ensuite on s'assure que
les guidelines sont clairs et documente bien ce qu'on a"). The guide gains
what the pass built and what he settled (v0.3.0).

24. **Which control a question takes is one table** (owner, of three
    ways shown: "Question ou énoncé"). Yes or no asked as a question is a
    segment, No then Yes; on or off said as a statement or a setting is a
    switch on its row; never an Off | On segment. This replaces "Switch for
    yes or no", which the studio's questions never followed. **The
    browser's own menu is kept for plain names** in a dense form or a
    table's filter (owner: "Permis pour des noms simples"), never for a
    choice that makes the thing itself. `guide/ui-style.md`, "Which
    control".
25. **One decimal sign, the point, in both languages, money too** (owner:
    "Tout au point, dans les deux langues"): 6.35 mm; $1,234.50 in English,
    1 234.50 $ in French; a number's thousands a space apart in French
    (12 000 rpm), which follows from it.
26. **How a page is put together is written** (from what the pass built,
    Claude, on the owner's word): the section "Pages" (top to bottom, a
    value one cell, nothing alone on a line, laid out in the width given,
    nothing floating over content, what a page does at its foot in sight),
    and in "Pieces" a check's line on two lines at most, a mark on a chosen
    picture card, a find field over a long list that opens on what is
    chosen, a setting as a row; a text put into the user's language whole;
    a tooltip one short sentence; names laid over a drawing kept apart and
    inside its frame; what is chosen about the chosen thing at a popup's
    foot. "Checking" looks for each.

After a third pass on the studio's UI, the same day (KGF decision 593; the
owner: "tu repars à neuf et tu refais une (troisième!) bonne passe sur le
UI", then "vas-y, construis tout"). The guide gains what it built. Written
from the studio as it is, by Claude on the owner's word; his to confirm on
seeing them (v0.4.0).

27. **What is pointed at is a veil, never the chosen tone.** KGF decision
    572 gave a hover the chosen tone, `--color-raise`: in a list, the row
    under the pointer read as chosen. A hover is now the text's colour at
    4 % (`--color-hover`) over whatever is there, worn as a background
    image (`--veil-hover`), so "Three states" are four. `guide/ui-style.md`, "Colour".
28. **The accent once, the rest quiet; red only for what is wrong.** An
    action or a state said on every line of a list is quiet (the accent
    under the pointer, a state's colour on its dot); a sentence is never in
    the accent, only the words that go somewhere; what is still to do is
    not red.
29. **A sentence keeps the measure**: 80 characters at most
    (`--measure`), however wide the page.
30. **What is pinned has a budget**: one line saying where one is, a
    section's title, the foot; a page's head scrolls with it. The same for
    a popup's foot, and what waits at a page's head is a line each from
    three. This amends decision 26's "a check's line on two lines at
    most", which stands for a check alone.
31. **Words that act are one of three** (a way with its sign last, a word
    that shows more here, a command that is a button), each drawn once.
32. **What gives way first is said, and the shell doesn't move**: the
    detail is cut before the name; a menu's cut answer is said whole under
    it; a state that comes and goes stands after the field; buttons stand
    before a list that grows; no bounce past a page's ends.
33. **One sign for a check, one meaning for a ring, one grid for a page,
    a ground known to what stands on it.**
34. **A word in a drawing is never under 9 px**: too narrow, the drawing
    keeps its picture and says its words under it, as text.
35. **A box to tick is in "Which control"** (several of a list, nothing
    done until a button), drawn as a field is. **A dialog has a veil, the
    shared popup of choices has none**: the guide said both had one, and
    the studio's popup never did, on purpose (what it changes stays in
    sight).

After a fourth pass on the studio's UI, the same day (KGF decision 596; the
owner: "un UI super slick et fonctionnel, puis des UI guidelines claires
pour toutes mes apps", then "vas-y, construis tout A et B, et C aussi" and
"prends les décisions sur les choses en suspens"). The guide gains what it
built. Written from the studio as it is, by Claude on the owner's word; his
to confirm on seeing them (v0.5.0).

36. **A secondary button reads its ground**, as a chip and a card do
    (decision 33's `--chip-ground`): a card sets it for what it holds. A
    card to pick has no outline.
37. **An answer is a word or two; its sentence stands under the control.**
    Two to four answers that each want a sentence are a segment of their
    names. A question with one answer is said, not asked.
38. **Many boxes to tick on a bar are behind one button** that says how
    many are ticked, never a row of chips that wraps.
39. **A count is a sentence written whole**, one for one and one for many,
    so every language has it in its own order.
40. **Mono is for what reads as a number**, value by value, in a column
    that holds both; a status said anywhere carries its sign.
41. **Columns are filled by section**; what holds nothing here is one line
    that names it.
42. **A page keeps its place when its layout changes**, and another thing
    opened keeps the kind of place. A split that can be dragged has a grip.
43. **Escape shuts one thing at a time**, the innermost first.
44. **The veil and the measure become the hub's tokens at its next tag**
    (`--kilroy-hover`, `--kilroy-measure`; Claude's choice among what was
    left open, the owner's to confirm): a second app will need both, and a
    value the guide gives without a token is typed again somewhere. Not
    built in this pass: no token changed, since the tag is his to ask for.

After a fifth pass on the studio's UI, the same day (KGF decision 599; the
owner, on its critique: "vas-y pour tout, A, B et C"). The guide gains what
it built, as rules for every app. Written from the studio as it is, by
Claude on the owner's word; his to confirm on seeing them (v0.5.0).

45. **A field's unit is in its well, straight after the value**; the same
    value in the other unit follows in grey when it fits; money's sign is
    where the language writes it. The guide said "units sit outside": on
    the label's line the unit was a page's width from its number.
46. **A find field finds what is shown**, in the language shown, accents
    and capitals aside, and still by the other language's name; one helper
    for every find field of an app.
47. **What the user wrote is never translated, a tooltip included, and
    translating has a budget**: a text the app has no words for is left as
    written after a set number of tries (a long note held the studio still
    for over a minute in French).
48. **French punctuation is Québec's**: no space before ? ! ;, one before
    a colon.
49. **A popup lays itself out by its own width**, covers a narrow column
    from its top, and has two cards a row before one.
50. **The details of what is selected follow the list**; their commands
    are one loud, one quiet and "⋯", the thing's own menu. What is open
    says so and offers no Open.
51. **A step with nothing to set yet is dimmed and walked past** by Back
    and Next.
52. **What a page still wants becomes a warning only after a try**; the
    button pressed with something missing goes to it.
53. **A short sentence under a field says what it is; an explanation waits
    behind "Why"**, shown while the page asks to be decided.
54. **What takes away on every line is grey until pointed at**; an error
    is said where the thing was done.
55. **A view the app framed is framed again when its window changes
    size**, until the user moves it. A message that comes and goes has
    room kept for it under a list.

After a sixth pass on the studio's UI, the same day (KGF decision 602; the
owner, on its critique: "construit tout"). Thirty-one points: twenty-five
were the studio not holding a rule already written here, six asked for a
rule of their own (56 to 61), none turned one round. Written from the
studio as it is, by Claude on the owner's word; his to confirm on seeing
them (v0.5.0).

56. **A separator never starts a line.** A line of items between dots that
    wraps breaks before an item; the dot is the item's, in its own
    padding.
57. **One sign at a line's end**: the way's arrow, or the caret, never
    both. What a press does to the card it is on is a quiet button, not
    the accent's text.
58. **A thing is said once on a page**: one way to the same place (a
    check's way is its own), a section not named as the field it holds, a
    count not said twice.
59. **A question of two short answers is one line in a column**, the
    question then its answers at the line's end; what an answer opens is
    indented under a rule. On a wide page laid out in cells it stands over
    its answers as a field's name does.
60. **In the mono, only the figure and its unit**: a dot, a percent sign,
    a word stand outside it. French thousands are a thin no-break space.
    A figure is shown as finely as it is read (a percent to one decimal),
    the data keeping what it holds.
61. **An icon is from a known set, unchanged, or the word; never an
    emoji.**
62. **Rules already written, said more closely** (none new): what gives
    way is measured, and at a page's foot Back becomes its arrow, then
    the second button its short word; a line of a list says one thing to
    do, the rest behind "⋯", and a phone's screen has two rows of head at
    most; a popup's find field comes first, the popup's width; a settings
    page's controls share one right edge; a thing far longer than thick is
    pictured by an end; a figure that leaves something out says so where
    it is shown; a name the app gives is said in the language shown
    wherever it stands. The way's example under "Words that act" is
    another sentence: the one it quoted now stands under a check that has
    the way.

After a seventh pass on the studio's UI, the same day (KGF decision 622;
the owner, on its critique: "construit tout"). Twenty-six points: most were
the studio not holding a rule already written here, seven asked for a rule
of their own (63 to 69). Written from the studio as it is, by Claude on the
owner's word; his to confirm on seeing them (v0.6.0).

63. **A figure and its unit never part**: one piece on a line; a unit that
    is a word stands outside the mono, a unit of measure inside it.
64. **One value, one precision on a screen**: a value is said as its field
    says it wherever it stands; a weight is written one way, by one
    formatter; an angle shows two decimals at most.
65. **A list opens on what is chosen, whole**: whole lines, the chosen
    item in sight entire; a list scrolls itself, never the page.
66. **Nothing says it is done of what isn't there**: a step with nothing
    to set on this kind of thing says so, never "Nothing left" in green; a
    note about something missing only when something is.
67. **What scrolls says so at its edge**: a bar wider than its screen
    fades where more of it is; a status line lets its labels go before its
    figures, measured.
68. **A card's title takes no tag that says nothing more**: what
    qualifies it is a sentence under it.
69. **A choice of many answers, each with its sentence, is answers, not a
    menu**, when it makes the thing itself: as wide as the line, cards
    where they don't hold, the chosen one's sentence under them.
70. **Rules already written, said more closely** (none new): a row's
    tools that come with the pointer come with the keyboard's focus too
    and stand on the chosen row where there is no pointer; a finish shown
    as a swatch shows the material under it, never an empty box; a name
    the app gives (an example it comes with) is said in the language
    shown while it keeps that name.

## 2026-12-10

After a review of the studio's look (KGF), each point shown as it is and as
proposed; the owner: "J'adore tout", then "je suis d'accord avec tout". The
guide has them now (`guide/ui-style.md`, `guide/voice.md`); no app has moved
to them yet.

15. **Titles are in Barlow Semi Condensed 600** (owner: "Police plaque"):
    the narrow lettering of a machine's plate and of a technical drawing,
    chosen among ten faces. Titles only (a page's title, the open thing's
    name, a section's question, a dialog's title); Geist stays for words,
    Geist Mono for numbers, and the word "Kilroy" of the logo stays Geist
    700 (5). `--kilroy-font-title`.
16. **What is chosen is a tone, not the accent** (owner). Chosen: raise.
    Acts: the full accent. Keyboard focus: the accent's line. Never mixed.
    This replaces "what is selected is a wash and a line of the accent"
    (KGF decision 163's rule): with the line on every chosen thing nothing
    read as chosen, and Guitares' amber sat beside the warning's orange.
    `--kilroy-accent-soft` had no use in a new piece and left once the
    apps were off it (23).
17. **A line is earned** (owner): around a field one types in, and between
    two panels of the same tone. A group of buttons is a plate of one tone,
    a secondary button a tone, a name that opens a menu text with its
    chevron.
18. **A scale, as tokens** (owner). Text: 12, 13, and titles at 18 and 28
    in the title face (the 15 and 24 shown to the owner, × 1.2 as they were
    drawn: a condensed face reads a size smaller); the base moves from 14 to
    13, the studio's own density. Control heights 28, 34, 40. Radii 6, 8,
    12. Measured on one screen of the studio before: 11 text sizes, 16
    button heights, 10 radii.
19. **Kilroy looks over a real line of the screen** (owner: "J'adore l'idée
    de Kilroy qui observe les panneaux"), where there is nothing else to
    see: an empty state, nothing left to fix, a long wait, a threshold. One
    pose, mute, one per screen, never on the working path, never moving.
20. **Kilroy signs** (owner): the title block of what an app prints, and
    one hidden place per app. In Guitares the neck pocket of the 3D model,
    in the model only (owner: "juste sur le modèle, pas de gravure").
21. **His two pixels alone** (owner: "en particulier les 2 pixels seuls"):
    blinking in turn for work in progress, in place of a spinning wheel;
    still for a change not yet saved as a version; the assistant's presence
    in its panel. `logos/<id>/pixels.svg`.
22. **The assistant is named Kilroy, with one voice across the apps**
    (owner's idea: "Est-ce que l'assistant pourrait s'appeler Kilroy ? Il
    pourrait avoir une certaine personnalité qui reviendrait entre les
    apps"). The drawing stays mute; the voice has one place, his panel, and
    only when spoken to; he says he is an AI. `guide/voice.md`. "Kilroy"
    now names the house and its assistant both.
23. **The accent's wash leaves the hub** (owner: "fais la phase D aussi",
    the last step of KGF's look plan). No app reads `--kilroy-accent-soft`
    any more (KGF moved off it with its decisions 572 to 582; the other apps
    never read it), so the products' sheets no longer give it: what is
    chosen is `--kilroy-raise` (16).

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

- **The veil and the measure as the hub's tokens** (`--kilroy-hover`,
  `--kilroy-measure`, in `tokens/tokens.json` and `dist/`): today they
  are the studio's own, in its `theme.css`, and the guide gives their
  values (decisions 27 and 29, v0.4.0). Decision 44 says yes, at the next
  tag; v0.5.0 is the guide alone, no token changed: the owner's to
  confirm, then to build.

- **How the apps pin the hub**: to a tag (`#v0.1.0`), so a change here
  reaches an app only when it upgrades; `dist/` committed, so an app never
  builds the hub. KGF is the first wired this way (2026-12-08).
