# Demo: eval case coverage check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every case in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 coverage_demo.py

## What it does

1. It receives 10 invented cases, each with an identifier and a category.
2. Intake rejects a duplicate item, a missing identifier, a missing category, and an unknown category, which leaves 6 accepted cases.
3. It counts the accepted cases by category and reports two cases in each of factual recall, reasoning, and safety.
4. It reports fairness as uncovered, because its count is zero.
5. It runs no evaluation and produces no score. The evaluations run count stays at zero.

## Expected result

Six cases are accepted and four are rejected, one for each named reason. One known category is reported as uncovered. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not a full evaluation harness. It calls no model, assigns no score, and reports no finding about any model or any topic. It counts invented cases by their stated category only, which is a first signal and not a full comparison.
