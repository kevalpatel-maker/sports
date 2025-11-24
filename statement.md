# Problem Statement -- Maha Tournament Competition 2025

Design and implement a Python program to simulate a multi-sport
tournament management system. The tournament includes **Kabaddi**,
**Cricket**, and **Football**, and the program must support
registration, match scheduling, team updates, and automatic match
simulations.

------------------------------------------------------------------------

## Objectives

1.  Allow users to register teams in different sports.
2.  Store details such as:
    -   Team Name\
    -   Coach Information\
    -   Players (11 for Kabaddi, 15 for Cricket/Football)\
3.  Auto-generate unique team codes.
4.  Allow users to view complete team information.
5.  Display upcoming match schedules.
6.  Simulate matches using random scoring rules.
7.  Maintain and update team records:
    -   Matches Played\
    -   Wins\
    -   Losses\
    -   Draws\
    -   Points\
8.  Support updating already registered information.

------------------------------------------------------------------------

## Functional Requirements

### 1. **Registration**

-   Different team sizes for each sport.
-   Auto team code creation (e.g., KAD-1, CRI-3).

### 2. **Team Information**

-   Display all stored details.
-   Validate team code entered by user.

### 3. **Match Schedule**

-   Based on number of remaining teams (odd/even logic).

### 4. **Match Simulation**

-   Random scoring:
    -   Kabaddi: 15--40 points\
    -   Cricket: 0--100 runs\
    -   Football: 0--10 goals\
-   Eliminates the losing team and progresses winners.

### 5. **Update System**

-   Modify team name, coach details, or player details.

------------------------------------------------------------------------

## Non-Functional Requirements

-   Fully console-based.
-   User-friendly step-by-step prompts.
-   No external storage or database required.
-   Uses Python's built-in features only.

------------------------------------------------------------------------

## Expected Outcome

A fully functional console application that: - Manages multiple sports -
Simulates tournament rounds - Tracks and displays team performance -
Provides a modular, extendable structure

This project demonstrates understanding of: - Python data structures\
- Functions and modular programming\
- Randomization\
- Logical flow control\
- Real-world system simulation
