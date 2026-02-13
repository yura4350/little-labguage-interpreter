Interpreter
====

This project implements various interpreter applications.

Name: Iurii Beliaev, Ethan Kothavale

### Timeline

Start Date: January 21, 2026

Finish Date:
    Phase 1 - January 30th, 2026
    Phase 2 - February 11th, 2026
    Phase 3 - February 12th, 2026

Hours Spent:
    - Ethan - 35
    - Iurii ~ 20


### Tutorial, LLMs, and other Code used
- [Turtle Tutorial](https://docs.python.org/3/library/turtle.html)
- Gemini - for a lot of the documentation

### Resource Attributions
- [Turtle Images from Trinket public image library](https://trinket.io/python/fcd2c5fff7)

### Running the Program

Main class:
- src/main.py - hardcode the input configuration file (set the DEFAULT_CONFIG variable)

Project structure:
data - 
    assets                  - images that to be used by the interpreters
    config_examples         - example configuration file formats for each language
    instruction_examples    - example input (source code) files for each language
    languages               - translations of every command in each language into Chinese and Spanish
    testing_input           - some illegal sample files for purpose of testing the interpreters
src - 
    core                    - functionality such as app building, config building, abstract classes,
                                etc. that is common between all three interpreters
    darwin                  - source code for the Darwin interpreter and simulation
    karel                   - source code for the Karel interpreter and simulation
    logo                    - source code for the Logo interpreter and simulation
tests - 
    core                    - tests for src/core components
    darwin                  - tests for src/darwin components
    karel                   - tests for src/karel components
    logo                    - tests for src/logo componenets


Data files needed:
- data/assets
- data/config_examples (for you to know how to structure the config files)
- data/instruction_examples - (a guide to the syntax for each language)

Key/Mouse inputs:

Known Bugs:
- In Logo, improper commands are not properly handled
- In Darwin:
    - World boundaries are not properly recognized (creatures will leave the world and come back)
    - Creatures can move on top of each other
- In Karel:
    - Loops execute every command in the loop in one timestep (one timestep per iteration)
    - Beepers are not vizualized
    - Walls are not vizualized
    - There is nothing distinguishing each tile from the background of the screen


### Notes/Assumptions

- In Karel:
    - User-defined functions also execute every command in the function in one timestep. This is a feature, not a bug.
    - Only one Robot is supported


### Impressions

