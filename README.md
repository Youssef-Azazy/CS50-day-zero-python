# Python Learning Journey

A hands-on record of my progress through [Harvard's CS50's Introduction to Programming with Python (CS50P)](https://cs50.harvard.edu/python/), supported by independent problem-solving practice on Exercism and HackerRank.

This repository documents the concepts I study, the exercises I implement, the problems I debug, and the work I verify. My priority is to build a strong understanding of Python fundamentals through consistent, practical work.

## Current Snapshot

**Last updated:** December 29, 2026  
**Personal study day:** Day 21  
**Personal study week:** Personal Week 04 in progress (started December 27, 2026)  
**Environment:** Python 3.13 · Visual Studio Code · Git · GitHub  
**Study schedule:** 6 days per week

| Learning area | Progress |
|---|---|
| CS50P Problem Set 0 | Completed |
| CS50P Problem Set 1 | Completed |
| CS50P Problem Set 2 — Loops | Completed; all five exercises passed CS50 Check |
| CS50P Problem Set 3 — Exceptions | All four exercises implemented; Grocery List and Outdated passed CS50 Check; Fuel Gauge and Taqueria results not confirmed |
| CS50P Problem Set 4 — Libraries | Emojize passed all check50 tests and was successfully submitted with submit50 |
| CS50P Shorts | First five foundational Shorts, all Loops Shorts, and all three Exceptions Shorts completed |
| Exercism overall progress | **24 exercises completed**; earned the **Prolific** badge on Exercism (22 previously confirmed + 2 additional Day 20 passes) |
| Exercism Triangle | Completed; all exercise tests passed on December 23, 2026 |
| Exercism GitHub archive | **24 Python solution files** currently tracked in this repository; the completed **Hello World** exercise is not yet represented in this folder |

Progress is recorded conservatively: implemented does not automatically mean tested, and tested does not automatically mean accepted by a platform.

---

## CS50P Course Progress

| Official week | Topic | Status |
|---|---|---|
| Week 00 | Functions and Variables | Completed |
| Week 01 | Conditionals | Completed |
| Week 02 | Loops | Lecture, Shorts, and Problem Set completed |
| Week 03 | Exceptions | Lecture and all three Shorts completed; all four Problem Set 3 exercises implemented; confirmed Check50 passes recorded below |
| Week 04 | Libraries | In progress; first 30 minutes of the lecture completed; Emojize passed and submitted |
| Week 05 | Unit Tests | Not started |
| Week 06 | File I/O | Not started |
| Week 07 | Regular Expressions | Not started |
| Week 08 | Object-Oriented Programming | Not started |
| Week 09 | Et Cetera | Not started |

### CS50P Shorts

Completed the first five Shorts:

1. Dictionaries
2. Dictionary Methods
3. For Loops
4. List Comprehensions
5. Dictionary Comprehensions

Also completed all Shorts for the Loops topic. On December 27, 2026, completed all three Exceptions Shorts: Debugging, Handling Exceptions, and Raising Exceptions.

---

## Problem Sets

### Problem Set 0 — Functions and Variables

**Status: Completed**

| Exercise | Main concepts |
|---|---|
| [Indoor Voice](Problem%20Sets/Problem%20Set%200/indoor.py) | String methods and lowercase conversion |
| [Playback](Problem%20Sets/Problem%20Set%200/playback.py) | Splitting and joining strings |
| [Making Faces](Problem%20Sets/Problem%20Set%200/faces.py) | String replacement |
| [Einstein](Problem%20Sets/Problem%20Set%200/einstein.py) | Arithmetic and exponentiation |
| [Tip Calculator](Problem%20Sets/Problem%20Set%200/tip.py) | Functions, numeric conversion, and formatted output |

### Problem Set 1 — Conditionals

**Status: Completed**

| Exercise | Main concepts |
|---|---|
| [Deep Thought](Problem%20Sets/Problem%20Set%201/deep.py) | String normalization and conditional logic |
| [Home Federal Savings Bank](Problem%20Sets/Problem%20Set%201/bank.py) | String comparison and conditional branches |
| [File Extensions](Problem%20Sets/Problem%20Set%201/extensions.py) | String methods, `endswith()`, and conditions |
| [Math Interpreter](Problem%20Sets/Problem%20Set%201/interpreter.py) | Input parsing, type conversion, and arithmetic |
| [Meal Time](Problem%20Sets/Problem%20Set%201/meal.py) | Functions, time conversion, and comparisons |

### Problem Set 2 — Loops

**Status: Completed**

All five exercises passed CS50 Check:

| Exercise / file | Main concepts | Status |
|---|---|---|
| [Camel Case](Problem%20Sets/Problem%20Set%202/camel.py) | String iteration, character checks, and camelCase-to-snake_case conversion | Passed CS50 Check |
| [Coke Machine](Problem%20Sets/Problem%20Set%202/coke.py) | `while` loops, input validation, accepted coin values, and change calculation | Passed CS50 Check |
| [Vanity Plates](Problem%20Sets/Problem%20Set%202/plates.py) | String length, validation rules, `isalpha()`, `isdigit()`, slicing, and indexing | Passed CS50 Check |
| [Twttr](Problem%20Sets/Problem%20Set%202/twttr.py) | String iteration, membership checks, filtering, and constructing a new string | Passed CS50 Check |
| [Nutrition](Problem%20Sets/Problem%20Set%202/nutrition.py) | Dictionaries, `input().lower()`, membership checks, and calorie lookup | Passed CS50 Check |

Problem Set 2 is completed; all five required exercises listed above passed CS50 Check.

### Problem Set 3 — Exceptions

**Implementation completed**

All four exercises have been implemented. Confirmed CS50 Check results are recorded individually below; an uploaded solution is not treated as passed unless its result is confirmed.

| Exercise / file | Main concepts | Status |
|---|---|---|
| [Fuel Gauge](Problem%20Sets/Problem%20Set%203/fuel.py) | Parsing a fraction, integer conversion, exception handling, input retry, percentage calculation, rounding, and conditional output | Implemented and uploaded; CS50 Check result not confirmed |
| [Grocery List](Problem%20Sets/Problem%20Set%203/grocery.py) | Lists, input normalization with `upper()`, `EOFError`, sorting, removing duplicates with `dict.fromkeys()`, and counting occurrences with `count()` | Passed CS50 Check |
| [Taqueria](Problem%20Sets/Problem%20Set%203/taqueria.py) | Dictionaries, membership checks, `title()`, accumulating totals, formatted currency output, and `EOFError` | Implemented and uploaded; CS50 Check result not confirmed |
| [Outdated](Problem%20Sets/Problem%20Set%203/outdated.py) | Dictionary lookup, string parsing, input validation, exception handling, and formatted date output | Passed CS50 Check on December 27, 2026 |

---

### Problem Set 4 — Libraries

**In progress**

| Exercise / file | Main concepts | Status |
|---|---|---|
| [Emojize](Problem%20Sets/Problem%20Set%204/emojize.py) | Importing and using an external library; reading user input; converting emoji shortcodes and aliases with `emoji.emojize()` | Passed all CS50 Check tests and successfully submitted with `submit50` on December 29, 2026 |

## Personal Learning Timeline

Personal study-day labels are separate from official CS50P week numbers.

### Personal Week 01 — Python Foundations (Days 01–06)

**Completed**

| Day | Focus | Work and concepts |
|---|---|---|
| Day 01 | Python basics | `print()`, `input()`, variables, basic data types, strings, comments, concatenation, `sep`, and `end` |
| Day 02 | Functions | `def`, parameters, arguments, function calls, `return`, default parameters, string methods, `split()`, and f-strings |
| Day 03 | String processing | `split()`, `join()`, `replace()`, numeric input, type conversion, and returning values |
| Day 04 | Conditionals | Boolean values, comparison and logical operators, `if / elif / else`, and `match/case` |
| Day 05 | Review and practice | Input validation, function review, Student Performance Analyzer, Simple Calculator, and Quantity Price Calculator |
| Day 06 | Integrated project | Student Academic Performance & Calculator System using functions, tuples, validation, grade calculations, program modes, and arithmetic operations |

### Personal Week 02 — Independent Practice and Loops

**Completed**

#### December 8, 2026 — Exercism and HackerRank

| Platform | Exercise | Concepts / progress |
|---|---|---|
| Exercism | [Currency Exchange](Exercism/Currency_Exchange.py) | Functions, arithmetic, exchange-rate calculations, floor division, modulo, and denominations; tests passed |
| Exercism | Ghost Gobble Arcade Game | Boolean logic (`and`, `or`, `not`) and function composition; tests passed |
| HackerRank | Python If-Else | Conditional statements and Boolean logic; completed |
| HackerRank | Arithmetic Operators / Division | Integer division and regular division; completed |
| HackerRank | What's Your Name? | Function parameters, input, and f-strings; completed |

#### December 9, 2026 — Functions and Decision Logic

| Platform | Exercise | Concepts / progress |
|---|---|---|
| Exercism | [Black Jack](Exercism/Black_Jack.py) | Card-value mapping, function composition, comparisons, Boolean logic, tuples, and chained comparisons; tests previously reported as passed |
| Exercism | [Meltdown Mitigation](Exercism/Meltdown_Mitigation.py) | Arithmetic, percentages, compound Boolean conditions, classification, and boundary cases; further correction and testing required |

#### December 10, 2026 — University Electronics Work

Focused on the Smart Water Tank Controller assignment and digital-circuit work. This day is recorded as electronics work, not Python progress.

#### December 11, 2026 — Strings and Slicing

| Platform | Exercise / file | Concepts / progress |
|---|---|---|
| Exercism | [Little Sister's Essay](Exercism/Little_Sister's_Essay.py) | `title()`, `endswith()`, `strip()`, and `replace()`; functions implemented, tests not confirmed |
| HackerRank | Mutations | String slicing, concatenation, and rebuilding strings; acceptance not confirmed |
| HackerRank | String Split and Join | `split()` and `join()`; acceptance not confirmed |
| HackerRank | Swap Case | `swapcase()`; acceptance not confirmed |
| Personal practice | [Day 09](week-01/Day_09.py) | String mutation using slicing and string immutability |

Deferred for later practice: Exercism's Make Word Groups and HackerRank's Capitalize! were postponed until loops and iteration had been studied.

#### December 12, 2026 — Loops and Problem Set 2

- Started the CS50P Loops lecture.
- Practiced `while` loops and condition-based repetition.
- Practiced `for` loops and fixed-count repetition.
- Used `range()` to generate numeric sequences.
- Practiced `while True` and `break` for input validation.
- Used the accumulator pattern, initializing a total and updating it with `+=`.
- Completed and passed CS50 Check for `camel.py` and `coke.py`.
- Practiced positive-number validation and repeated output using `for` and `range()` in [Day 10](week-01/Day_10.py).

#### December 13, 2026 — Iteration, Data Structures, and String Processing

| Work / file | Concepts practiced | Progress |
|---|---|---|
| [Student rectangle exercise](week-01/Day_11.py) | Lists of dictionaries, dictionary-key access, `None`, nested loops, row/column logic, f-strings, and `ljust()` | Implemented and reviewed |
| [Little Sister's Vocabulary](Exercism/Little_Sister's_vocanulary.py) | Prefix construction, iteration, string accumulation, suffix handling, `endswith()`, `split()`, and indexing | Functions implemented; tests not confirmed |
| [Twttr](Problem%20Sets/Problem%20Set%202/twttr.py) | String iteration, membership checks, filtering characters, and constructing a new string | Passed CS50 Check |
| String-method review | `isalpha()`, `isdigit()`, `isalnum()`, `startswith()`, and `endswith()` | Studied and practiced |

#### December 14, 2026 — Dictionaries, Dictionary Methods, and Problem Solving

| Work / file | Concepts practiced | Progress |
|---|---|---|
| CS50P Shorts | Dictionaries and Dictionary Methods | First two Shorts completed at this stage |
| [Day 12 practice](week-01/Day_12.py) | Creating dictionaries, `keys()`, `values()`, key-based access, `get()`, `update()`, `len()`, `pop()`, and `clear()`; combining dictionaries with loops and functions | Implemented and reviewed |
| [Card Games](Exercism/Card_Games.py) | Lists, `range()`, concatenation, membership checks, averages, indexing, loops, and list mutation | Functions implemented; tests not confirmed |
| [Vanity Plates](Problem%20Sets/Problem%20Set%202/plates.py) | Input validation, string length, `isalpha()`, `isdigit()`, slicing, indexing, and plate-number rules | Passed CS50 Check |

This practice explored dictionary keys and values, retrieving values by key, and the difference between `pop()` (removing one selected item) and `clear()` (removing all items).

### Personal Week 03 — Day 14

**Date:** December 15, 2026  
**Status:** Completed

#### Day 14 — Queue / Lists Practice, Nutrition, CS50P Shorts, and Treasure Records

**Queue and Lists practice**

Completed seven exercises and confirmed that all tests passed:

1. `add_me_to_the_queue`
2. `find_my_friend`
3. `add_me_with_my_friends`
4. `remove_the_mean_person`
5. `how_many_namefellows`
6. `remove_the_last_person`
7. `sorted_names`

Topics practiced:

- Adding and removing list elements.
- Searching for elements.
- Working with names and list positions.
- Sorting lists.
- Combining list operations with functions.

**CS50P Problem Set 2**

Completed and passed CS50 Check for:

- `camel.py`
- `coke.py`
- `plates.py`
- `twttr.py`
- `nutrition.py`

Problem Set 2 is completed; all five required exercises passed CS50 Check.

**Nutrition exercise**

- Used a fruit dictionary to map fruit names to calories.
- Practiced `input().lower()` for input normalization.
- Used the `in` operator to check whether a fruit exists in the dictionary.
- Completed and submitted the exercise.

**CS50P Shorts**

Completed the first five Shorts:

1. Dictionaries
2. Dictionary Methods
3. For Loops
4. List Comprehensions
5. Dictionary Comprehensions

**Treasure Records exercise — Azara and Rui**

Implemented the functions for processing and cleaning records from two sources:

| Function | Purpose |
|---|---|
| `get_coordinate()` | Extracted coordinate information using Tuple Unpacking |
| `convert_coordinate()` | Converted coordinate data into a Tuple |
| `compare_records()` | Compared coordinates from two records |
| `create_record()` | Combined matching records into a structured record |
| `clean_up()` | Removed the redundant coordinate field and generated a cleaned report |

Concepts practiced:

- Tuple unpacking.
- Nested Tuples and Lists.
- Indexing and slicing.
- Mutable vs. immutable data types.
- Converting between Lists and Tuples.
- List methods: `pop()` and `append()`.
- Iterating through nested data structures.
- Comparing Tuple values.
- Conditional statements and function return values.
- Converting data to Strings using `str()`.
- Joining Strings using `join()`.
- Newline formatting using `\n`.

**Key learning from `clean_up()`:**

I converted each inner Tuple into a List so I could remove the unwanted element with `pop(1)`. I then converted the cleaned List back into a Tuple, collected the records, and used `str()` with `join()` to build a multiline report.

This exercise reinforced the difference between mutable Lists and immutable Tuples, and showed how to transform nested structured data into formatted text.


### Personal Week 03 — Day 15

**Date:** December 19, 2026  
**Status:** Completed

#### Day 15 — Exercism: Mecha Munch Management

Completed the **Mecha Munch Management** exercise and confirmed that **all tasks passed** on Exercism.

Implemented the following functions:

| Function | Purpose |
|---|---|
| `add_item()` | Added items to the user's shopping cart and updated item counts |
| `read_notes()` | Counted repeated notes using a dictionary |
| `update_recipes()` | Applied recipe updates to an existing dictionary |
| `sort_entries()` | Sorted shopping-cart entries alphabetically |
| `send_to_store()` | Combined cart quantities with aisle information and sorted the store list in reverse alphabetical order |
| `update_store_inventory()` | Reduced inventory quantities, preserved aisle and refrigeration data, and marked zero-quantity items as `Out of Stock` |

**Concepts practiced:**

- Dictionary copying and updating.
- Counting occurrences with `dict.get()`.
- Iterating through dictionaries and using `items()`.
- Sorting dictionary entries with `sorted()` and `reversed()`.
- List concatenation and slicing.
- Membership checks with `in`.
- Conditional logic and handling missing keys.
- Preserving nested data while constructing an updated dictionary.
- Translating a multi-step problem specification into small, testable functions.

**Files added to the repository:**

- [Day 15 practice file](week-02/Day_15.py)
- [Mecha Munch Management solution](Exercism/Mecha_Munch_Managment.py)
- [Inventory Management practice](Exercism/Inventory_Management.py) — implementation uploaded; full test result not confirmed.


### Personal Week 03 — Day 16

**Date:** December 23, 2026  
**Status:** Completed

#### Day 16 — Python Sets and Exercism Practice

**Independent Python practice — [Day 16](week-02/Day_16.py)**

Worked on a food and drink classification task using Python Sets and reusable functions.

Implemented:

| Function | Purpose |
|---|---|
| `clean_ingredients()` | Converted an ingredient collection into a set and returned it with the dish name as a tuple |
| `check_drinks()` | Used `isdisjoint()` to determine whether a drink contains any listed alcohol ingredients |
| `categorize_dish()` | Used `issubset()` to classify ingredients against dietary-category sets |
| `tag_special_ingredients()` | Used `intersection()` to identify special ingredients |
| `compile_ingredients()` | Used `update()` to combine ingredients from multiple dishes |
| `separate_appetizers()` | Used set difference to separate dishes from appetizers |
| `singleton_ingredients()` | Used `difference()` to find ingredients outside a supplied intersection |

**Concepts practiced:**

- Creating and converting Sets.
- Set methods: `isdisjoint()`, `issubset()`, `intersection()`, `update()`, and `difference()`.
- Iterating through collections.
- Tuple construction and unpacking.
- Function composition and returning structured data.
- Using imported constants to keep category data separate from processing logic.

**New Exercism files uploaded:**

| Exercise | File | Progress |
|---|---|---|
| Triangle | [Triangle.py](Exercism/Triangle.py) | All exercise tests passed |
| Locomotive Engineer | [Locomotive_Engineer.py](Exercism/Locomotive_Engineer.py) | Solution uploaded; test status not recorded here |
| Leap | [Leap.py](Exercism/Leap.py) | Solution uploaded; test status not recorded here |

The Triangle exercise reinforced validation rules, Boolean logic, reusable validation functions, and the distinction between equilateral, isosceles, and scalene triangles. The Exercism definition used here treats an equilateral triangle as isosceles.

### Personal Week 03 — Day 17

**Date:** December 24, 2026  
**Status:** Completed

#### Day 17 — CS50P Exceptions and Fuel Gauge

Studied the CS50P Exceptions lecture and worked on the Fuel Gauge problem from Problem Set 3.

**Concepts practiced:**

- Handling expected runtime errors with `try` and `except`.
- Catching `ValueError` for invalid integer input and malformed fractions.
- Catching `ZeroDivisionError` when the denominator is zero.
- Using `else` to separate successful execution from exception handling.
- Using `while True` and `break` to control repeated input.
- Splitting a fraction string with `split("/")`.
- Converting input values with `int()`.
- Calculating and rounding a percentage with `round()`.
- Applying conditional logic to display `E`, `F`, or a percentage.

**Files uploaded:**

- [Fuel Gauge — Problem Set 3](Problem%20Sets/Problem%20Set%203/fuel.py)
- [Day 17 practice file](week-02/Day_17.py)

**Progress note:** The solution was uploaded to GitHub. CS50 Check acceptance has not been confirmed, and input validation for all negative-number edge cases still needs review.


### Personal Week 03 — Day 18

**Date:** December 26, 2026  
**Status:** Completed — Personal Week 03 finished

#### Day 18 — CS50P Problem Set 3 and Exceptions Shorts

Worked on the Exceptions problem set and completed the third personal study week.

**Problem Set 3 progress:**

- Completed Grocery List and confirmed that it passed CS50 Check.
- Implemented and uploaded Taqueria; its CS50 Check result has not been confirmed.
- Fuel Gauge remains uploaded; its CS50 Check result has not been confirmed.

**Concepts practiced:**

- Handling end-of-input with `EOFError` and `break`.
- Working with lists using `append()`, `sort()`, and `count()`.
- Removing duplicate values with `dict.fromkeys()` while retaining first-occurrence order.
- Using `sorted()` / `sort()` and understanding the difference between returning a new sorted list and modifying a list in place.
- Iterating over unique items and counting their occurrences in the original list.
- Using dictionaries for menu-price lookup and membership checks.
- Updating a running total with `+=` and formatting currency with an f-string.
- Understanding loop placement so final output is printed only after all input has been collected.

**CS50P Shorts:**

- Completed all three Exceptions Shorts: Debugging, Handling Exceptions, and Raising Exceptions.

**Personal study milestone:**

- Day 18 completed.
- Personal Week 03 completed (Days 13–18).
- Personal Week 04 began on December 27, 2026.


### Personal Week 04 — Day 19

**Date:** December 27, 2026  
**Status:** Completed

#### Day 19 — Completing CS50P Exceptions and Outdated

Completed the remaining CS50P Exceptions learning materials and worked through the Outdated problem.

**Lecture and Shorts:**
- Completed the CS50P Exceptions lecture.
- Completed all three Exceptions Shorts:
  1. Debugging
  2. Handling Exceptions
  3. Raising Exceptions

**Problem Set 3:**
- Completed the implementation of all four exercises: Fuel Gauge, Taqueria, Grocery List, and Outdated.
- Confirmed that Outdated passed CS50 Check on December 27, 2026.
- Grocery List was previously confirmed as passed.
- Fuel Gauge and Taqueria remain listed as implemented; their CS50 Check results are not recorded as confirmed here.

**Concepts reinforced through Outdated:**
- Using a dictionary to map month names to month numbers.
- Parsing two different date formats.
- Using strip(), split(), and replace() to normalize and parse input.
- Validating month and day ranges.
- Handling invalid input with ValueError, try, except, and else.
- Re-prompting with while True, continue, and break.
- Formatting output with f-strings and zero-padding (:02).

**File:** [Day 19 — Outdated practice](week-03/Day_19.py)

**Milestone:** The Exceptions lecture and all Exceptions Shorts are now complete. Personal Week 04 started on December 27, while the official CS50P Week 04 topic (Libraries) remains upcoming.

### Personal Week 04 — Day 20

**Date:** December 28, 2026  
**Status:** Completed

#### Day 20 — Exercism Problem Solving and Python Fundamentals

Worked on five Exercism exercises and uploaded their solution files to the repository.

**Exercise progress:**

| Exercise | File | Progress |
|---|---|---|
| [Bob](Exercism/bob.py) | `bob.py` | Implemented and uploaded; test result not confirmed |
| [Darts](Exercism/Darts.py) | `Darts.py` | Implemented and uploaded; test result not confirmed |
| [Perfect Numbers](Exercism/Perfect_Numbers.py) | `Perfect_Numbers.py` | Final solution passed Exercism tests; the currently committed GitHub file is an earlier draft and still needs to be synchronized with the verified version |
| [Raindrops](Exercism/Raindrops.py) | `Raindrops.py` | Passed Exercism tests |
| [Reverse String](Exercism/Reverse_String.py) | `Reverse_String.py` | Implemented and uploaded; test result not confirmed |

**Concepts practiced:**

- Using the modulo operator (`%`) to identify divisors and test divisibility.
- Generating numeric sequences with `range()`, including custom step values.
- Iterating directly over a `range` object without converting it into a list.
- Building a list of proper divisors with `append()`.
- Summing numeric collections with the built-in `sum()` function.
- Classifying numbers through `if / elif / else` conditions.
- Validating input and raising `ValueError` for non-positive values.
- Working with strings using `strip()`, `isspace()`, `isupper()`, and `endswith()`.
- Reversing strings through slicing with a negative step (`[::-1]`).
- Building output strings with an accumulator and using `or` as a fallback expression.
- Applying the distance formula to determine Darts scoring zones; explored `math.sqrt()` as an additional approach, without treating the Libraries topic as completed.
- Briefly exploring the Python Standard Library's `string` module and its ASCII letter constants (`ascii_lowercase`, `ascii_uppercase`, and `ascii_letters`); this was exploratory and does not mean the CS50P Libraries topic is completed.

**Verified Day 20 outcomes:** Raindrops and Perfect Numbers passed their Exercism tests. Bob, Darts, and Reverse String are recorded as implemented and uploaded, but their test results have not been confirmed. The Perfect Numbers file in the current GitHub commit is an earlier draft; the README records the verified local result without claiming that the committed file has already been updated.

**Repository update:** Five Day 20 solution files were added to the Exercism archive. The root README was updated to reflect the new study day and verified progress.

---

## Python Practice — December 29, 2026

Practiced the following Python concepts:

- Dictionaries with unique keys and random values.
- Random selection with `random.choice()`, `random.randint()`, and shuffling a list with `random.shuffle()`.
- Calculating an arithmetic mean with `statistics.mean()`.
- Reading command-line arguments with `sys.argv`.
- Using the `emoji` library and its alias language option to convert emoji shortcodes.
- Practiced the Exercism Pangram problem using a loop and counter, Sets with `all()`, and `issuperset()`; completion and test acceptance are not confirmed.

### Personal Week 04 — Day 21

**Date:** December 29, 2026  
**Status:** In progress

#### Day 21 — CS50P Libraries, Python Standard Library, and Exercism Practice

**Exercism — Pangram (practice; not yet confirmed as completed):**

Worked on the Pangram problem, which checks whether a sentence contains every letter of the English alphabet.

Explored three implementations:

1. **Loop and counter:** Created a Set from `string.ascii_lowercase`, iterated over the 26 letters, checked each letter against `sentence.lower()`, and counted the matches.
2. **Set membership with `all()`:** Converted the lowercased sentence into a Set, then used `all()` with a generator expression to verify that every lowercase English letter is present.
3. **Set comparison with `issuperset()`:** Converted the sentence into a Set and checked whether it contains the complete lowercase English alphabet using `issuperset()`.

**Concepts practiced:**
- Creating Sets and using them to remove duplicate characters.
- Case normalization with `lower()`.
- Iterating over `string.ascii_lowercase`.
- Checking membership with `in`.
- Using `all()` with a generator expression.
- Comparing Sets with `issuperset()`.
- Understanding that punctuation, spaces, and repeated letters do not prevent the alphabet-coverage check.

**Progress note:** These were learning and implementation exercises. Passing the Exercism test suite and completing the platform exercise have not been confirmed.

**CS50P Libraries:**
- Completed the first 30 minutes of the Libraries lecture.
- Completed and successfully submitted the Emojize problem from Problem Set 4; all check50 tests passed.

**Python concepts practiced:**
- Generating random selections with `random.choice()` and random integers with `random.randint()`.
- Creating a dictionary with 10 unique keys using a `while` loop and checking key membership.
- Exploring an alternative approach using `random.shuffle()` to shuffle a list before iterating over it.
- Calculating the arithmetic mean with `statistics.mean()`.
- Inspecting command-line arguments with `sys.argv`.
- Using the external `emoji` library and `emoji.emojize()` with `language="alias"` to convert emoji shortcodes and aliases.
- Practicing the Exercism Pangram problem through three approaches; exercise completion and test acceptance are not confirmed.

## Independent Practice — Exercism

| Exercise | Progress |
|---|---|
| Loops | Six functions implemented; complete exercise test suite passed on December 16, 2026 |
| Mecha Munch Management | Six functions implemented; all tasks passed on December 19, 2026 |
| Inventory Management | Core inventory functions implemented; full test result not confirmed |
| Guido's Gorgeous Lasagna | Completed |
| Currency Exchange | Tests reported as passed |
| Ghost Gobble Arcade Game | Tests reported as passed |
| Black Jack | Tests previously reported as passed |
| Meltdown Mitigation | Requires correction and further testing |
| Little Sister's Essay | Functions implemented; tests not confirmed |
| Little Sister's Vocabulary | Functions implemented; tests not confirmed |
| Make Word Groups | Practiced; platform submission / test result not confirmed |
| Card Games | Functions implemented; test result not confirmed |
| Cater Waiter | Solution uploaded; test result not confirmed |
| Chaitana's Colossal Coaster | Solution uploaded; test result not confirmed |
| Collatz Conjecture | Solution uploaded on December 27, 2026; test result not confirmed |
| Grains | Solution uploaded on December 26, 2026; test result not confirmed |
| Leap | Solution uploaded; test result not confirmed |
| Locomotive Engineer | Solution uploaded; test result not confirmed |
| Making the Grade | Solution uploaded; test result not confirmed |
| Tisbury Treasure Hunt | Solution uploaded; test result not confirmed |
| Bob | Implemented and uploaded on December 28, 2026; test result not confirmed |
| Darts | Implemented and uploaded on December 28, 2026; test result not confirmed |
| Perfect Numbers | Passed Exercism tests on December 28, 2026; the committed GitHub file is an earlier draft and needs synchronization |
| Raindrops | Passed Exercism tests on December 28, 2026 |
| Reverse String | Implemented and uploaded on December 28, 2026; test result not confirmed |
| Pangram | Practiced multiple approaches on December 29, 2026; completion and test result not confirmed |

### Exercism Practice Archive

The Exercism account has reached **24 completed exercises**: 22 previously confirmed completions plus the two additional Day 20 exercises, Raindrops and Perfect Numbers, whose tests passed. The GitHub `Exercism/` folder currently contains **24 uploaded Python solution files**. The completed **Hello World** exercise is still not represented in this folder. The table below inventories the 24 files currently present in GitHub. File presence alone does not imply that every listed file passed its test suite.

| # | Exercise file |
|---:|---|
| 1 | [Black Jack](Exercism/Black_Jack.py) |
| 2 | [Card Games](Exercism/Card_Games.py) |
| 3 | [Cater Waiter](Exercism/Cater_Waiter.py) |
| 4 | [Chaitana's Colossal Coaster](Exercism/Chaitana's_Colossal_Coaster.py) |
| 5 | [Currency Exchange](Exercism/Currency_Exchange.py) |
| 6 | [Ghost Gobble Arcade Game](Exercism/Ghost_Gobble_Arcade_Game.py) |
| 7 | [Grains](Exercism/Grains.py) |
| 8 | [Guido's Gorgeous Lasagna](Exercism/Guido's_Gorgeous_Lasagna.py) |
| 9 | [Inventory Management](Exercism/Inventory_Management.py) |
| 10 | [Leap](Exercism/Leap.py) |
| 11 | [Little Sister's Essay](Exercism/Little_Sister's_Essay.py) |
| 12 | [Little Sister's Vocabulary](Exercism/Little_Sister's_vocanulary.py) |
| 13 | [Locomotive Engineer](Exercism/Locomotive_Engineer.py) |
| 14 | [Making the Grade](Exercism/Making_the_Grade.py) |
| 15 | [Mecha Munch Management](Exercism/Mecha_Munch_Managment.py) |
| 16 | [Meltdown Mitigation](Exercism/Meltdown_Mitigation.py) |
| 17 | [Tisbury Treasure Hunt](Exercism/Tisbury_Treasure_Hunt.py) |
| 18 | [Triangle](Exercism/Triangle.py) |
| 19 | [Collatz Conjecture](Exercism/Collatz_Conjecture.py) |
| 20 | [Bob](Exercism/bob.py) |
| 21 | [Darts](Exercism/Darts.py) |
| 22 | [Perfect Numbers](Exercism/Perfect_Numbers.py) |
| 23 | [Raindrops](Exercism/Raindrops.py) |
| 24 | [Reverse String](Exercism/Reverse_String.py) |

**Completed on Exercism but not yet uploaded to this repository:** Hello World.

**Platform milestone:** 24 Exercism exercises completed — Prolific badge earned. The repository archive currently tracks 24 solution files. The completed exercise not yet archived is Hello World. Five additional files are present from Day 20; their test status is recorded individually above.

---

## Exercism Loops — Additional Light Practice

On December 16, 2026, I completed an additional light practice session ahead of a university exam. This session was recorded separately and did not change the Day 14 study-day label.

The following functions passed the exercise test suite:

- `round_scores`
- `count_failed_students`
- `above_threshold`
- `letter_grades`
- `student_ranking`
- `perfect_score`

Concepts included loops, conditions, counters, list comprehensions, `round()`, `zip()`, nested lists, indexing, and early returns.

## HackerRank Progress

| Exercise | Progress |
|---|---|
| Say "Hello, World!" With Python | Practiced |
| Python If-Else | Completed |
| Arithmetic Operators | Completed |
| What's Your Name? | Completed |
| Python Division | Completed |
| Swap Case | Implemented; acceptance not confirmed |
| String Split and Join | Implemented; acceptance not confirmed |
| Mutations | Implemented; acceptance not confirmed |
| Capitalize! | Deferred until suitable iteration practice |

---

## Independent Projects

| Project | Description |
|---|---|
| [Student Academic Performance & Calculator System](week-00/Day_06.py) | Multi-function program for student grades, validation, reports, and basic arithmetic |
| [Calculator](Projects/calculator.py) | Command-line arithmetic practice and numeric formatting |
| Student Performance Analyzer | Student performance calculations |
| Simple Calculator | Basic arithmetic operations |
| Quantity Price Calculator | Quantity-based price calculations |

---

## Skills Practiced

| Category | Concepts |
|---|---|
| Python fundamentals | Variables, data types, input, output, and expressions |
| Functions | Parameters, arguments, return values, and function composition |
| Conditional logic | `if`, `elif`, `else`, and `match/case` |
| Boolean logic | `and`, `or`, `not`, and comparisons |
| Strings | Methods, slicing, formatting, immutability, and membership tests |
| String properties | `isalpha()`, `isdigit()`, `isalnum()`, `startswith()`, `endswith()`, `lower()`, and `ljust()` |
| Iteration | `for`, `while`, `range()`, and string iteration |
| Loop control | `break`, `while True`, and accumulator patterns |
| Data structures | Lists, Dictionaries, Tuples, lists of dictionaries, and nested lists |
| Dictionary operations | `keys()`, `values()`, key-based lookup, `get()`, `update()`, `pop()`, and `clear()` |
| List operations | `append()`, `pop()`, sorting, indexing, and list comprehensions |
| Tuple operations | Tuple unpacking, indexing, conversion, and immutability |
| String construction | `str()`, `join()`, concatenation, and newline formatting |
| Problem-solving | Input validation, debugging, boundary conditions, and testing |

---

## Repository Structure

- `Problem Sets/` — CS50P problem-set solutions, organized by official problem-set week.
- `Exercism/` — Independent Exercism exercises.
- `HackerRank/` — Independent HackerRank practice.
- `Projects/` — Small independent Python projects.
- `Reviews/` — Learning reviews and revision notes.
- `week-00/` — Personal Week 01 archive and its six study days.
- `week-01/` — Personal practice files and review work.
- `week-02/` — CS50P Loops lecture notes and progress.
- `week-03/` — Exceptions course README and Day 19 personal practice file.
- `week-04/` to `week-09/` — Folders reserved for later CS50P topics.
- `Elzero_Course/` — Earlier Python learning material, kept separate from CS50P.

## Learning Workflow

1. Study a concept through CS50P.
2. Reproduce examples independently.
3. Experiment with different inputs and approaches.
4. Solve related exercises on Exercism and HackerRank.
5. Test normal cases and edge cases.
6. Debug mistakes and understand their causes.
7. Commit the work to GitHub.
8. Update this documentation without overstating completion.

**Core principle:** Understanding, independent problem-solving, and verified progress take priority over the number of exercises completed.

## Tools and Resources

- [CS50P — Harvard](https://cs50.harvard.edu/python/)
- [Python Documentation](https://docs.python.org/3/)
- [Exercism](https://exercism.org/)
- [HackerRank](https://www.hackerrank.com/)
- Python 3.13
- Visual Studio Code
- Git and GitHub

## Repository

[**Youssef-Azazy / CS50-day-zero-python**](https://github.com/Youssef-Azazy/CS50-day-zero-python)

This repository is a work in progress and reflects the learning process as it happens. Exercise status is recorded carefully: implemented does not automatically mean tested, and tested does not automatically mean accepted by a platform.

**Keep learning. Keep building. Stay consistent. Trust the process.**
