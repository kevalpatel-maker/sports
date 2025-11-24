# Maha Tournament Competition 2025

A Python console app to manage a multi-sport tournament (Kabaddi, Cricket, Football). Supports team registration, viewing and updating details, match scheduling, and simulated gameplay. Uses simple data structures with auto-generated codes and resets each run. Ideal for learning Python logic.


This project is a Python-based console application designed to manage a
multi-sport tournament consisting of Kabaddi, Cricket, and
Football.

The system features: - Team Registration\
- Viewing Team Information\
- Scheduling Matches\
- Updating Team Information\
- Simulating Matches\
- Maintaining Records

------------------------------------------------------------------------

## Features

### Team Registration

Users can register new teams under any of the three sports. Each
registration collects: - Team Name\
- Coach Details\
- Player Details\
- Auto-generated Team Code


### Team Information

Displays full team details including: - Coach Information\
- All Players with Name, Age, Jersey No.\
- Team Match Record


### Match Scheduling

Based on the number of teams, the program shows opponent team or assigns
a bye.


### Update Team Details

Users can update: - Team Name\
- Coach Information\
- Player Information


### Play Matches

Randomized match simulation: - Cricket → Runs\
- Kabaddi → Points\
- Football → Goals

Teams proceed or get eliminated based on match results.


## Project Structure

    |-- main.py
    |-- readme.md
    |-- statement.md


## How to Run

1.  Install Python (3.8+ recommended)

2.  Run the program:

    ``` bash
    python main.py
    ```

3.  Follow on-screen instructions.


## Notes

-   The system uses simple dictionaries and functions---no external
    libraries needed besides Python's `random`.
-   Data is reset on each program run because no database is used.

------------------------------------------------------------------------

## Author

Created for learning and demonstration of Python logic, data structures,
and console applications.
