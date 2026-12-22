# Eval case coverage check pattern

A pattern note and a small runnable reference demo for checking which categories an evaluation case set covers before any evaluation is run. The pattern connects to the LLM evaluation work of Nirmeet Rao and to his published GenAI bias mitigation research, listed under the identifier IJISRT24JUL1248. This repository shows one small mechanism that supports that kind of work, which is a coverage check that counts accepted cases by category and names any known category with no case at all.

## The problem

An evaluation can look complete while one whole category has no case in it. A run over such a set reports scores for the categories that were covered and stays silent about the category that was missed. A case with no category recorded cannot be counted anywhere. A case in a category nobody defined cannot be placed against the plan for the set.

The fix is to check coverage at intake, before any evaluation runs. A case needs an identifier and a category inside the known set. Among accepted cases, the counts by category show where the set is strong and where it is thin. A known category with a count of zero is named as uncovered, so the gap is fixed by adding a case rather than discovered after scores are reported. A case that fails intake is never counted. It goes back with its reason named.

## What the pattern requires

1. Every case carries an identifier and a category.
2. Intake rejects a case with no identifier as a missing identifier, a repeated identifier as a duplicate item, a case with no category as a missing category, and a category outside the known set as an unknown category.
3. The known category list is held in one place, so every case is judged against the same set.
4. Only accepted cases are counted, and each accepted case is counted in exactly one category.
5. Every known category with a count of zero is reported as uncovered.
6. A rejected case is never counted. It goes back with its reason named.
7. No evaluation is run by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented cases into the check. Six cases are accepted, four are rejected for four named reasons, the accepted cases are counted as two in each of three categories, and one known category is reported as uncovered. No evaluation is run and no score is produced. All of its built in checks pass.

The docs folder holds the pattern note: why coverage is checked before an evaluation runs, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not an evaluation harness and it runs no model. It works on invented cases in memory only, reads no file from disk, and contacts no model provider. A real system would add the steps this demo does not model, such as writing cases for the uncovered category, running the evaluation, and scoring the outputs. None of those are modeled here. No paper methods, measurements, or findings are claimed beyond the topic and the identifier above, and no score or outcome number is claimed.

## Links

1. LLM eval harness: https://github.com/zaczee77/llm-eval-harness
2. LLM eval rubric pattern: https://github.com/zaczee77/llm-eval-rubric-pattern
3. Consistency check pattern: https://github.com/zaczee77/consistency-check-pattern
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
