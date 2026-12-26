# CS50P Week 02 — Loops

## Lecture and Shorts Progress

- [x] Completed the CS50P Loops lecture.
- [x] Completed all Shorts for the Loops topic.
- [x] Completed the first five foundational Shorts:
  - Dictionaries
  - Dictionary Methods
  - For Loops
  - List Comprehensions
  - Dictionary Comprehensions

## Topics and Practice

| Topic | Status | Practice |
|---|---|---|
| while loops | Practiced | Repeated input until the amount due reaches zero |
| for loops | Practiced | Repeated actions a fixed number of times |
| range | Practiced | Generated sequences from 0 to n - 1 and from 1 to n |
| break and while True | Practiced | Validated positive-number input |
| Accumulator pattern | Practiced | Initialized total = 0 and updated it using total += number |
| Strings and iteration | Practiced | Iterated over strings, checked character properties, and filtered characters |
| Lists | Practiced | Worked with a list of student dictionaries |
| Dictionaries | Studied and practiced | Created dictionaries, iterated through keys and values, and retrieved values by key |
| Dictionary methods | Studied and practiced | Used get(), update(), pop(), and clear() |
| len | Practiced | Used sequence and dictionary length to control iteration |
| Membership | Practiced | Used in and not in with strings and dictionaries |
| Nested loops | Practiced | Built a hollow square / rectangle using row and column loops |

## Problem Set 2

| Exercise | File | Status |
|---|---|---|
| Camel Case | [camel.py](../Problem%20Sets/Problem%20Set%202/camel.py) | Passed CS50 Check |
| Coke Machine | [coke.py](../Problem%20Sets/Problem%20Set%202/coke.py) | Passed CS50 Check |
| Just setting up my twttr (Remove Vowels) | [twttr.py](../Problem%20Sets/Problem%20Set%202/twttr.py) | Passed CS50 Check |
| Vanity Plates | [plates.py](../Problem%20Sets/Problem%20Set%202/plates.py) | Passed CS50 Check |
| Nutrition | [nutrition.py](../Problem%20Sets/Problem%20Set%202/nutrition.py) | Passed CS50 Check |

**Overall status:** Problem Set 2 completed; all five exercises passed CS50 Check.

## Independent Practice

- [Day 10](../week-01/Day_10.py): positive input validation with while True and break; repeated output using for and range.
- [Student rectangle exercise — Day 11](../week-01/Day_11.py): list of dictionaries, nested loops, row/column logic, formatted strings, and ljust.
- [Day 12 — Dictionaries](../week-01/Day_12.py): dictionary creation, keys(), values(), key-based lookup, get(), update(), pop(), clear(), len(), and a small guessing-game experiment using while.
- [Little Sister's Vocabulary](../Exercism/Little_Sister's_vocanulary.py): prefix construction, iteration, string accumulation, suffix handling, split, and indexing.
- String-method review: isalpha, isdigit, isalnum, startswith, and endswith.
- [Card Games](../Exercism/Card_Games.py): functions for round lists, membership, card averages, and list mutation; test result not confirmed.

## Learning Notes

- A for loop can iterate over strings, lists, dictionary keys, and dictionary values.
- A loop variable can represent each item directly; range and indexing are useful when the position is needed.
- A dictionary key can be used to retrieve its corresponding value with dictionary[key].
- keys() returns the dictionary's keys; values() returns its values.
- get() can provide a fallback when a key is missing.
- update() adds or updates dictionary entries.
- pop(key) removes one selected entry and returns its value; clear() removes all entries.
- len() can be used to control a loop based on the number of remaining dictionary entries.
- A list of dictionaries can represent structured records such as students.
- Nested loops can separate row logic from column logic.
- Accumulation with += builds a result incrementally.
- String filtering can be implemented by constructing a new string from characters that meet a condition.

## Learning Workflow

Study the concept, reproduce it independently, test normal and boundary inputs, debug mistakes, and record whether the work is implemented, tested, or passed.
