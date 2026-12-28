
import argparse
import csv
import datetime
import sys

FIELDS = ["date", "category", "amount", "note"]
CATEGORIES = ["Food", "Travel", "Books", "Mobile", "Rent", "Fun", "Other"]
DEFAULT_FILE = "expenses.csv"


def parse_amount(text):
    try:
        amount = float(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Amount must be a valid number.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    return amount


def parse_date(text):
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise ValueError("Invalid date. Use YYYY-MM-DD.")


def load_expenses(path):
    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return [
                {
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"]),
                    "note": row["note"]
                }
                for row in reader
            ]
    except FileNotFoundError:
        return []


def save_expense(path, expense):
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(expense)


def month_summary(expenses, month):
    monthly = [
        e for e in expenses
        if e["date"].startswith(month)
    ]

    by_category = {}

    for expense in monthly:
        category = expense["category"]
        amount = float(expense["amount"])
        by_category[category] = by_category.get(category, 0) + amount

    total = sum(float(e["amount"]) for e in monthly)

    largest = max(
        monthly,
        key=lambda e: float(e["amount"]),
        default=None
    )

    return {
        "total": total,
        "by_category": by_category,
        "largest": largest,
        "count": len(monthly)
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Track daily expenses.")
    parser.add_argument("--file", default=DEFAULT_FILE)

    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add")
    add.add_argument("--date", default=datetime.date.today().isoformat())
    add.add_argument("--category", required=True, choices=CATEGORIES)
    add.add_argument("--amount", required=True)
    add.add_argument("--note", default="")

    sub.add_parser("list")

    summary = sub.add_parser("summary")
    summary.add_argument("--month", required=True)

    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            expense = {
                "date": parse_date(args.date).isoformat(),
                "category": args.category,
                "amount": parse_amount(args.amount),
                "note": args.note
            }

            save_expense(args.file, expense)
            print(
                f"Saved: {expense['date']}  {expense['category']}  "
                f"Rs {expense['amount']:.2f}"
            )

        elif args.command == "list":
            for e in load_expenses(args.file):
                print(
                    f"{e['date']}  {e['category']:<8} "
                    f"Rs {e['amount']:>9.2f}  {e['note']}"
                )

        else:
            result = month_summary(load_expenses(args.file), args.month)

            print(f"\nExpense Summary: {args.month}")
            print("-" * 40)
            print(f"Total spent: Rs {result['total']:.2f}")
            print(f"Number of expenses: {result['count']}")

            print("\nCategory-wise expenses:")

            for category, amount in sorted(
                result["by_category"].items(),
                key=lambda item: item[1],
                reverse=True
            ):
                print(f"{category:<12} Rs {amount:.2f}")

            largest = result["largest"]

            if largest:
                print("\nLargest expense:")
                print(
                    f"{largest['category']} - "
                    f"Rs {float(largest['amount']):.2f}"
                )
            else:
                print("\nNo expenses found.")

    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
