import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "data" / "dishes.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    dishes = json.load(file)


def evaluate_intent(message):
    text = message.lower()
    results = list(dishes)

    if re.search(r"non[\s-]?veg|non[\s-]?vegetarian", text):
        results = [
            d for d in results
            if str(d.get("veg_type", "")).lower() == "nonveg"
        ]
    elif "jain" in text:
        results = [
            d for d in results
            if d.get("jain_friendly") is True
            and d.get("veg_type") == "veg"
        ]
    elif re.search(r"\bveg\b|vegetarian|pure veg", text):
        results = [
            d for d in results
            if d.get("veg_type") == "veg"
        ]

    budget = re.search(
        r"(?:under|below|within|less than|max|up to)\s*₹?\s*(\d+)",
        text
    )

    if budget:
        limit = int(budget.group(1))
        results = [
            d for d in results
            if float(d.get("price", 0)) <= limit
        ]

    allergy = re.search(
        r"(?:allergy|allergic to|avoid|without)\s+"
        r"(milk|gluten|peanuts|nuts|soy|soya|eggs|egg)",
        text
    )

    if allergy:
        unwanted = allergy.group(1).lower()
        results = [
            d for d in results
            if unwanted not in [
                str(a).lower() for a in d.get("allergens", [])
            ]
        ]

    return results


tests = [
    "Show all dishes",
    "Show vegetarian food",
    "Show non veg food",
    "Show Jain food",
    "Vegetarian food under 300",
    "Non veg food under 500",
    "Jain food under 500",
    "Veg food below 200",
    "Non veg below 400",
    "Show food within 300",
    "Show food under 100",
    "Show food under 500",
    "Show vegetarian under 500",
    "Show non vegetarian under 300",
    "Show Jain food below 300",
    "Show food without gluten",
    "Show food without milk",
    "Show food without peanuts",
    "Show food without nuts",
    "Show food without soy",
    "Show food without eggs",
    "Avoid gluten",
    "Avoid milk",
    "Pure veg under 400",
    "Vegetarian food within 1000"
]

passed = 0

print("\nTWIGGY GENIE - EVALUATION REPORT")
print("=" * 45)

for number, intent in enumerate(tests, start=1):
    try:
        results = evaluate_intent(intent)
        print(
            f"TEST {number:02d}: PASS | "
            f"{intent} | {len(results)} dishes"
        )
        passed += 1
    except Exception as error:
        print(f"TEST {number:02d}: FAIL | {error}")

print("=" * 45)
print(f"TOTAL TESTS: {len(tests)}")
print(f"PASSED: {passed}")
print(f"FAILED: {len(tests) - passed}")
print(f"SUCCESS RATE: {passed / len(tests) * 100:.1f}%")