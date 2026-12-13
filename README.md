# CS50P — Python Learning Journey

A practical repository documenting my progress through **[Harvard's CS50's Introduction to Programming with Python (CS50P)](https://cs50.harvard.edu/python/)**.

I use this repository to organize lecture practice, problem-set solutions, review notes, and independent Python projects. My focus is on understanding programming fundamentals, solving problems independently, debugging carefully, and writing clear code.

## Learning Goals

- Build a strong foundation in Python and programming logic.
- Improve independent problem-solving and debugging skills.
- Write readable, maintainable code.
- Apply concepts through exercises and practical projects.
- Build a foundation for further study in software engineering and AI.

## Course Progress — Official CS50P Weeks

| Course section | Topics | Status |
|---|---|---|
| Week 00 | Functions, variables, expressions, and foundational Python | Lecture and Problem Set 0 completed; continued practical review |
| Week 01 | Conditionals, Boolean logic, and `match/case` | Lecture, related Shorts, and all five Problem Set 1 exercises completed |
| Week 02 | Loops | In progress — started the lecture and practiced `while`, `for`, `range()`, `break`, and accumulator logic; Problem Set 2 is underway |
| Week 03 | Exceptions | Not started |
| Week 04 | Libraries | Not started |
| Week 05 | Unit Tests | Not started |
| Week 06 | File I/O | Not started |
| Week 07 | Regular Expressions | Not started |
| Week 08 | Object-Oriented Programming | Not started |
| Week 09 | Et Cetera | Not started |

*Official CS50P week numbers are separate from my personal six-day study schedule.*

## Personal Learning Progress

### Personal Week 01 — Days 01–06: Completed

| Personal day | Focus | Main work |
|---|---|---|
| Day 01 | Python fundamentals | Practiced `print()`, `input()`, variables, basic data types, strings, comments, concatenation, and output formatting with `sep` and `end`. |
| Day 02 | Functions and Problem Set 0 | Practiced functions, parameters, arguments, default values, string methods, `split()`, and f-strings. Completed all five Problem Set 0 exercises. |
| Day 03 | Functions and string processing | Reinforced function-based programs and practiced `split()`, `join()`, `replace()`, numeric input, and returning multiple values. |
| Day 04 | Conditionals and Problem Set 1 | Practiced Boolean values, comparison and logical operators, `if/elif/else`, and `match/case`. Completed all five Problem Set 1 exercises. |
| Day 05 | Review and independent practice | Reviewed functions, parameters, arguments, return values, and input validation. Built a Student Performance Analyzer, Simple Calculator, and Quantity Price Calculator. Started Camel Case but did not complete it. |
| Day 06 | Integrated project | Built a Student Academic Performance & Calculator System using functions, tuples, validation, grade calculations, conditional program modes, and calculator operations. |

### Personal Week 02 — Day 01 (2026-12-08)

Started the second personal study week with independent practice on Exercism and HackerRank.

| Platform | Exercise | Concepts / progress |
|---|---|---|
| Exercism | [Currency Exchange](Exercism/Currency_Exchange.py) | Functions, arithmetic, exchange-rate calculations, floor division, modulo, and denomination handling. Exercism tests passed. |
| HackerRank | [Python If-Else](HackerRank/If-Else.py) | Conditional statements, Boolean logic, comparison, and `range()`. |
| HackerRank | [Arithmetic Operators](HackerRank/Division.py) | Integer division (`//`) versus regular division (`/`). |
| HackerRank | [What's Your Name?](HackerRank/What_is_Your_Name.py) | Function parameters, input, function calls, and f-strings. |
| Exercism | [Ghost Gobble Arcade Game](Exercism/Ghost_Gobble_Arcade_Game.py) | Boolean logic using `and`, `or`, and `not`, plus function composition. The learner reports that the corrected solution passed all tests. |

**Day 01 summary:** Practiced five exercises across Exercism and HackerRank. The learner reports successful completion of Ghost Gobble and Currency Exchange. Note: the currently committed Ghost Gobble file still shows the earlier reversed argument order in the `lose()` call inside `win()`; the repository copy should be synchronized with the tested solution.

*The Guido's Gorgeous Lasagna exercise was part of earlier practice and is intentionally not counted as work completed on this day.*

### Personal Week 02 — Day 02 (2026-12-09)

Practiced two Exercism exercises and documented the solutions in the repository.

| Platform | Exercise | Main concepts / progress |
|---|---|---|
| Exercism | [Black Jack](Exercism/Black_Jack.py) | Card-value mapping, functions, function composition, comparisons, Boolean logic, tuples, chained comparisons, and decision-making. Implemented `value_of_card()`, `higher_card()`, `value_of_ace()`, `is_blackjack()`, `can_split_pairs()`, and `can_double_down()`. |
| Exercism | [Meltdown Mitigation](Exercism/Meltdown_Mitigation.py) | Arithmetic calculations, percentage calculations, compound Boolean conditions, conditional classification, and boundary conditions. Implemented `is_criticality_balanced()`, `reactor_efficiency()`, and `fail_safe()`. |

**Day 02 review:** The Black Jack implementation was reported as passing the exercise tasks. The Meltdown Mitigation implementation is documented as practice; its `fail_safe()` range needs a boundary correction so that 90% and 110% are included in `NORMAL` (`90 <= percentage <= 110`). Do not mark this exercise fully complete until the code is corrected and its tests pass.

## Recent Practice — Personal Week 02, Days 02–03

### Day 02 — Review and continued practice (2026-12-09)

Continued working with Python functions, conditional logic, and problem-solving through Exercism and HackerRank. The repository's Day 08 archive records the Black Jack exercise, while the Exercism folder also contains the Meltdown Mitigation implementation. No separate GitHub commit dated 2026-12-10 appears in the repository history, so no new upload is attributed to that date.

| Platform | Exercise | Main concepts | Status |
|---|---|---|---|
| Exercism | [Black Jack](Exercism/Black_Jack.py) | Function composition, card-value mapping, comparisons, Boolean logic, tuples, and chained comparisons | Implementation recorded; exercise was reported as passing |
| Exercism | [Meltdown Mitigation](Exercism/Meltdown_Mitigation.py) | Arithmetic, percentages, Boolean conditions, classification, and boundary cases | In progress; `fail_safe()` boundary behavior still needs correction and tests |

### Day 03 — Strings and slicing (2026-12-11)

Focused on string processing and practicing methods that operate on immutable strings.

| Platform | Exercise | Main concepts | Status |
|---|---|---|---|
| Exercism | [Little Sister's Essay](Exercism/Little_Sister's_Essay.py) | `title()`, `endswith()`, `strip()`, and `replace()` | Four functions implemented; test result not confirmed |
| HackerRank | [Mutations](HackerRank/Mutations.py) | String slicing, concatenation, and rebuilding a string | Solution implemented and reviewed; acceptance not confirmed |
| HackerRank | [String Split and Join](HackerRank/String_%20Split_and_Join.py) | `split()` and `join()` | Solution recorded; acceptance not confirmed |
| HackerRank | [Swap Case](HackerRank/sWAP_cASE.py) | `swapcase()` | Solution recorded; acceptance not confirmed |
| Personal practice | [Day 09](week-01/Day_09.py) | Reimplemented string mutation using slicing | Added to the repository |

**Learning notes:** Practiced how strings can be transformed using built-in methods and how slicing can construct a new string without modifying the original. Also reviewed the difference between writing a solution and confirming that all platform tests pass.

**Deferred until studying loops:** Exercism's *Make Word Groups* and HackerRank's *Capitalize!* were intentionally postponed. The next CS50P topic is loops; these exercises will be revisited after studying iteration rather than using concepts ahead of the course.

### Day 04 — Loops (2026-12-12)

Started the CS50P Loops lecture and watched approximately 40 minutes. Practiced loop control flow through the lecture examples, independent exercises, and the first Problem Set 2 tasks.

| Work | Concepts / implementation | Status |
|---|---|---|
| CS50P lecture — Loops | Revisited iteration and loop control flow | In progress; approximately 40 minutes watched |
| [Camel Case](Problem%20Sets/Problem%20Set%202/camel.py) | Iterating through a string, checking uppercase characters with `isupper()`, and converting camelCase boundaries to snake_case | CS50 check results reported as passed for the tested inputs |
| [Coke Machine](Problem%20Sets/Problem%20Set%202/coke.py) | `while` loop, input conversion, accepted coin values, updating the remaining amount, and calculating change | Learner reports successful completion |
| [Day 10 review](week-01/Day_10.py) | `while True`, `break`, positive-number validation, `for`, and `range()` | Independent practice recorded; not a CS50P submission |
| Additional loop practice | Printed a sequence from 1 to n and used an accumulator with `total += number` | Implemented and reviewed; formal test result not recorded |

**Problem Set 2 status:** Work has started, but the problem set is not yet complete. Only the two listed exercise files are currently committed in the Problem Set 2 folder. Continue with the remaining course exercises and verify each submission separately before marking the set complete.

## Problem Sets

### Problem Set 0 — Completed

Solutions for all five exercises in CS50P Problem Set 0:

| Exercise | Main concepts |
|---|---|
| [Indoor Voice](Problem%20Sets/Problem%20Set%200/indoor.py) | String methods and lowercase conversion |
| [Playback](Problem%20Sets/Problem%20Set%200/playback.py) | Splitting and joining strings |
| [Making Faces](Problem%20Sets/Problem%20Set%200/faces.py) | String replacement |
| [Einstein](Problem%20Sets/Problem%20Set%200/einstein.py) | Arithmetic and exponentiation |
| [Tip Calculator](Problem%20Sets/Problem%20Set%200/tip.py) | Functions, numeric conversion, and formatted output |

### Problem Set 1 — Completed

Solutions for all five exercises in CS50P Problem Set 1:

| Exercise | Main concepts |
|---|---|
| [Deep Thought](Problem%20Sets/Problem%20Set%201/deep.py) | String normalization and conditional logic |
| [Home Federal Savings Bank](Problem%20Sets/Problem%20Set%201/bank.py) | String comparison and conditional branches |
| [File Extensions](Problem%20Sets/Problem%20Set%201/extensions.py) | String methods, `endswith()`, and conditional logic |
| [Math Interpreter](Problem%20Sets/Problem%20Set%201/interpreter.py) | Input parsing, numeric conversion, and arithmetic operators |
| [Meal Time](Problem%20Sets/Problem%20Set%201/meal.py) | Functions, time conversion, and chained comparisons |

## CS50P Week 01 — Conditionals

Completed the Conditionals lecture, related Shorts, and all five Problem Set 1 exercises. Topics practiced include Boolean expressions, comparison and logical operators, `if` / `elif` / `else`, `match/case`, and conditional problem-solving.

## Week 00 — Daily Practice Archive

The [week-00 folder](week-00/README.md) contains the daily Python practice files from my first personal study week. The folder name is retained as part of the repository structure; it does not represent the official CS50P week number.

| File | Description |
|---|---|
| [Day_01.py](week-00/Day_01.py) | Initial Python practice: user input, variables, and formatted output |
| [Day_02.py](week-00/Day_02.py) | Functions, parameters, string methods, and f-strings |
| [Day_03.py](week-00/Day_03.py) | Numeric input and conditional grade classification |
| [Day_04.py](week-00/Day_04.py) | Input validation, Boolean logic, and `match/case` game recommendation |
| [Day_05.py](week-00/Day_05.py) | Functions, multiple return values, addition, and multiplication |
| [Day_06.py](week-00/Day_06.py) | Student Academic Performance & Calculator System |
| [Week 01 archive notes](week-00/README.md) | Six-day progress log and practice notes |

## Independent Practice and Projects

| Project | Description |
|---|---|
| [Calculator](Projects/calculator.py) | Command-line arithmetic practice, numeric formatting, and a square function using `return` |
| [Student Academic Performance & Calculator System](week-00/Day_06.py) | A multi-function program for student grades, validation, reports, and basic arithmetic operations |

Additional programs built during Personal Day 05:

- Student Performance Analyzer
- Simple Calculator
- Quantity Price Calculator

These were practical review exercises focused on functions, return values, and input validation.

## Reviews

The [Reviews folder](Reviews/README.md) contains short learning reviews written to reinforce concepts and record what I can explain and reproduce independently.

- [Day 01 Review](Reviews/Day_01_Review.py)
- [Day 02 Review](Reviews/Day_02_Review.py)
- [Day 03 Review](Reviews/Day_03_Reviews/Day_03_Review.py)

## Previous Python Practice

The [Elzero_Course folder](Elzero_Course/) contains exercises and projects from my earlier Python study, kept separate from the CS50P course material.

## Repository Structure

```text
CS50-day-zero-python/
├── Elzero_Course/                 # Previous Python course practice
├── Exercism/                      # Independent Exercism exercises
├── HackerRank/                    # Independent HackerRank exercises
├── Problem Sets/
│   ├── Problem Set 0/             # Five completed CS50P exercises
│   └── Problem Set 1/             # Five completed CS50P exercises
├── Projects/                      # Independent Python projects
│   └── calculator.py
├── Reviews/                       # Daily learning reviews
├── week-00/                       # Personal Week 01 archive (six study days)
│   ├── Day_01.py
│   ├── Day_02.py
│   ├── Day_03.py
│   ├── Day_04.py
│   ├── Day_05.py
│   ├── Day_06.py
│   └── README.md
├── week-01/                       # CS50P Week 01 notes and Personal Week 02 Day 01
│   ├── Day_07.py
│   └── README.md
├── week-02/                       # CS50P Week 02: Loops
├── week-03/                       # CS50P Week 03: Exceptions
├── week-04/                       # CS50P Week 04: Libraries
├── week-05/                       # CS50P Week 05: Unit Tests
├── week-06/                       # CS50P Week 06: File I/O
├── week-07/                       # CS50P Week 07: Regular Expressions
├── week-08/                       # CS50P Week 08: Object-Oriented Programming
└── week-09/                       # CS50P Week 09: Et Cetera
```

## Learning Workflow

1. **Study** the lecture and identify its main concepts.
2. **Recall** examples without copying them.
3. **Experiment** with different inputs and approaches.
4. **Solve** exercises independently.
5. **Review** mistakes and clarify weak points.
6. **Build** small programs that apply what I have learned.

## Tools

- Python
- Visual Studio Code
- Git and GitHub
- Harvard CS50P
- Exercism
- HackerRank

---

This repository is a work in progress. It documents my actual learning process, with an emphasis on consistency, independent problem-solving, and strong programming fundamentals.
