from collections import defaultdict

def category_report(expenses):
    summary = defaultdict(float)

    for exp in expenses:
        summary[exp["category"]] += exp["amount"]

    return dict(summary)

def total_expense(expenses):
    return sum(exp["amount"] for exp in expenses)