# Shelter slide sets (2027 edition)

Rebuilt December 2026 from booklets 4A and 4B and the Evidence Finder. See the project note
"Shelter slide sets: full rebuild".

- `build_slide_set_6.js`: Slide Set 6 Affordability, a complete pptxgenjs script. It also holds the
  shared helpers (theme, layouts, Key notes slide, cards, tables).
- `slides7.js`, `slides8.js`, `slides9.js`: the slide content for Social Housing, Homelessness and
  Discrimination. `assemble.py` joins each to the helpers from the Set 6 script.
- `mk.sh N "Name" slidesN.js`: assemble, build, validate and render one deck.

Needs Node with pptxgenjs, react-icons and sharp, and the pptx skill's `apply_theme.js`.
Every section opens with a "Key notes" slide (the `notes()` helper): five dot points, each a bold
lead-in and a full sentence,
three key terms, three pieces of law or evidence.

Each set has its own colour for its title and section slides (`SETCOL`): 6 teal, 7 gold,
8 terracotta, 9 plum, matching the Shelter hub colours.

Set 1 (The Nature of Shelter, green) is built the same way: `./mk.sh 1 "The Nature of Shelter" slides1.js`. Its content comes from Shelter booklet 1 (2027 edition, v2).
