# CS50P Week 03 — Exceptions

**Last updated:** December 27, 2026  
**Status:** Lecture completed · All Shorts completed · Problem Set 3 implementation completed

This README tracks the official CS50P Week 03 curriculum. Personal study-week numbering is tracked separately in the main repository README.

## Lecture

- [x] Exceptions lecture completed.

### Core concepts covered

- Syntax errors and runtime errors.
- Exceptions such as ValueError, NameError, and ZeroDivisionError.
- Handling errors with try and except.
- Using else when no exception occurs.
- Re-prompting with while True and break.
- Using pass when an invalid attempt should be ignored and retried.
- Raising exceptions with raise.
- Debugging and tracing program behavior.

## Shorts

- [x] Debugging
- [x] Handling Exceptions
- [x] Raising Exceptions

All three Exceptions Shorts are completed.

## Problem Set 3

All four exercises have been implemented. The table distinguishes confirmed CS50 Check results from solutions whose acceptance has not been confirmed.

| Exercise | File | Status |
|---|---|---|
| Fuel Gauge | [fuel.py](../Problem%20Sets/Problem%20Set%203/fuel.py) | Implemented and uploaded; CS50 Check result not confirmed |
| Felipe's Taqueria | [taqueria.py](../Problem%20Sets/Problem%20Set%203/taqueria.py) | Implemented and uploaded; CS50 Check result not confirmed |
| Grocery List | [grocery.py](../Problem%20Sets/Problem%20Set%203/grocery.py) | Passed CS50 Check |
| Outdated | [outdated.py](../Problem%20Sets/Problem%20Set%203/outdated.py) | Passed CS50 Check on December 27, 2026 |

## Independent Practice

- [Day 19 — Outdated](Day_19.py): parsed numeric and month-name date formats, validated input, handled invalid entries, and formatted dates as YYYY-MM-DD.

### Concepts reinforced

- Dictionary-based month lookup.
- String parsing with strip(), split(), and replace().
- Input validation and boundary checks.
- Exception handling with try, except, and else.
- Re-prompting with loops and continue.
- f-string formatting and zero-padding.

## Learning Notes

- Catch only the exceptions that the program can reasonably handle.
- Keep the original input available when its formatting matters for validation.
- Validate the input format as well as the values extracted from it.
- A successful implementation, a locally tested program, and a CS50 Check pass are different progress states; record each accurately.

## Course Reference

- [CS50P Week 3 — Exceptions](https://cs50.harvard.edu/python/weeks/3/)
