"""Eval case coverage check reference demo.

Plain Python, no external packages, no network calls.
Every case below is invented for illustration.
This runs no evaluation and produces no score.
"""

KNOWN_CATEGORIES = {"factual recall", "reasoning", "safety", "fairness"}

SAMPLE_CASES = [
    {"id": "case 1", "category": "factual recall"},
    {"id": "case 2", "category": "factual recall"},
    {"id": "case 3", "category": "reasoning"},
    {"id": "case 4", "category": "reasoning"},
    {"id": "case 5", "category": "safety"},
    {"id": "case 6", "category": "safety"},
    {"id": "case 6", "category": "safety"},
    {"id": "", "category": "reasoning"},
    {"id": "case 7", "category": ""},
    {"id": "case 8", "category": "translation"},
]


def check_coverage(cases):
    accepted = []
    rejections = []
    seen_ids = set()
    counts = {name: 0 for name in KNOWN_CATEGORIES}

    for item in cases:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        category = item.get("category", "")
        if not category:
            rejections.append("missing category")
            continue
        if category not in KNOWN_CATEGORIES:
            rejections.append("unknown category")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        counts[category] += 1

    uncovered = sorted(name for name, count in counts.items() if count == 0)

    return {
        "received": len(cases),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "counts": counts,
        "uncovered": uncovered,
        "evaluations_run": 0,
    }


def main():
    result = check_coverage(SAMPLE_CASES)

    print("Eval case coverage check reference demo")
    print("All sample cases are invented.")
    print(f"Cases received: {result['received']}")
    print(f"Cases accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for name in sorted(result["counts"]):
        print(f"Count for {name}: {result['counts'][name]}")
    print(f"Uncovered categories: {', '.join(result['uncovered'])}")
    print(f"Evaluations run: {result['evaluations_run']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing category",
        "missing identifier",
        "unknown category",
    ]
    assert result["counts"] == {
        "factual recall": 2,
        "reasoning": 2,
        "safety": 2,
        "fairness": 0,
    }
    assert result["uncovered"] == ["fairness"]
    assert result["evaluations_run"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
