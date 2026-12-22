# Pattern note: check eval case coverage before an evaluation runs

## Why coverage is checked before an evaluation runs

A score is only meaningful for the categories that were actually tested. If a category has no case, the evaluation says nothing about that category, yet a summary of scores can read as if the whole set was covered. Checking coverage first puts the gap at the intake step, where the fix is to add a case for the missing category rather than to qualify a finished report.

Counting accepted cases by category also gives the reviewer a clear picture of balance. A category with many cases and a category with one case are both covered, but they do not support the same confidence, and the counts make that difference visible before any score is produced.

## Why a rejected case is never counted

A case with no identifier cannot be told apart from a repeat of itself, and a case in an unknown category cannot be placed against the plan for the set. Counting either one would produce a coverage picture that nobody can trace. Holding rejected cases out of the count keeps each count explainable, case by case.

## Why the known category list lives in one place

When the known categories are scattered, two parts of a system can accept different categories and neither part is clearly wrong. Holding the list in one place gives the whole system a single definition of a covered category, and adding a category becomes one deliberate edit that can be reviewed.

## Why a zero count is reported instead of passed over

A category with no case produces no score and no error, so it is easy to miss in a report that only lists what ran. Naming every zero count category as uncovered turns a silent gap into an explicit item that someone can act on.

## What the demo models

1. A known category list holding factual recall, reasoning, safety, and fairness.
2. Intake checks for identifier, duplicate, category presence, and known category.
3. A count of accepted cases by category.
4. A report of known categories whose count is zero.
5. A count of evaluations run, which stays at zero.

## What the demo does not model

1. Evaluation. The demo runs no model and scores no output.
2. Case writing. The demo writes no case for an uncovered category.
3. Findings. The demo reports no finding about any model or any category.
4. Remediation. The demo adds no case and reruns nothing.

## Grounding

The pattern connects to the LLM evaluation work of Nirmeet Rao and to his published GenAI bias mitigation research, listed under the identifier IJISRT24JUL1248. No paper methods, measurements, or findings are claimed beyond the topic and the identifier. The demo is framed as a reference demo only, and the cases and categories in the demo are invented for illustration.
