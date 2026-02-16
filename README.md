# Interpreter

This project implements multiple interpreter applications.

**Authors:** Iurii Beliaev, Ethan Kothavale

## Timeline

- **Start Date:** January 21, 2026
- **Finish Date:**
  - Phase 1 - January 30, 2026
  - Phase 2 - February 11, 2026
  - Phase 3 - February 12, 2026

## Hours Spent

- Ethan: 30-35
- Iurii: ~35

## Tutorials, LLMs, and Other Code Used

- [Python Turtle Tutorial](https://docs.python.org/3/library/turtle.html)
- Gemini (used for documentation support)

## Resource Attributions

- [Turtle images from Trinket public image library](https://trinket.io/python/fcd2c5fff7)

## Running the Program

Main entry point:

- `src/main.py` - takes a configuration file through CLI or can use `DEFAULT_CONFIG`

## Project Structure

```text
interpreter_team03/
├── data/
│   ├── FOLDER_PURPOSE.md
│   ├── assets/
│   ├── config_examples/
│   ├── instruction_examples/
│   ├── languages/
│   └── testing_input/
├── src/
│   ├── FOLDER_PURPOSE.md
│   ├── __init__.py
│   ├── conftest.py
│   ├── main.py
│   ├── core/
│   ├── darwin/
│   ├── karel/
│   └── logo/
└── tests/
    ├── __init__.py
    ├── core/
    ├── darwin/
    ├── karel/
    └── logo/
```

- `data/`: assets, example configs/instructions, translations, and invalid test inputs
- `src/`: shared core plus interpreter implementations (`darwin`, `karel`, `logo`)
- `tests/`: test suites for `core`, `darwin`, `karel`, and `logo`

## Data Files Needed

- `data/assets`
- `data/config_examples` (reference for config file structure)
- `data/instruction_examples` (syntax examples for each language)

## Key/Mouse Inputs

(Add controls here if applicable.)

## Known Bugs

### Darwin

- World boundaries are not properly recognized (creatures can leave the world and return).
- Creatures can move on top of each other.

### Karel

- Loops execute every command in the loop in one timestep (one timestep per iteration).
- Beepers are not visualized.
- Walls are not visualized.
- Tiles are not visually distinguishable from the background.

## Notes / Assumptions

### Karel

- User-defined functions also execute every command in the function in one timestep (feature, not a bug).
- Only one robot is supported.

## Impressions

(Add final reflections here.)