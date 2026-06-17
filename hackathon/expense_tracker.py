from datetime import datetime

# ──────────────────────────────────────────────
#  Pre-loaded sample expenses so reviewers can
#  see real output the moment the program starts
# ──────────────────────────────────────────────
expenses = [
    {"date": "2025-06-01", "amount": 120.00, "category": "food",     "note": "Canteen lunch"},
    {"date": "2025-06-03", "amount": 239.00, "category": "recharge", "note": "Monthly mobile recharge"},
    {"date": "2025-06-05", "amount": 85.00,  "category": "travel",   "note": "Auto to college"},
]

VALID_CATEGORIES = ["food", "travel", "recharge", "other"]

monthly_budget = 1500.00


def divider(char="─", width=50):
    print(char * width)


def total_spent():
    return sum(e["amount"] for e in expenses)


def check_budget_warning():
    spent = total_spent()
    if spent >= monthly_budget:
        print(f"\n  ⚠️  WARNING: You have crossed your monthly budget!")
        print(f"     Budget: ₹{monthly_budget:.2f}  |  Spent: ₹{spent:.2f}")
    elif spent >= monthly_budget * 0.80:
        remaining = monthly_budget - spent
        print(f"\n  ⚠️  Heads up: You've used 80%+ of your budget.")
        print(f"     Only ₹{remaining:.2f} left out of ₹{monthly_budget:.2f}")



def add_expense():
    print("\n  [ Add New Expense ]")
    divider()

    # Date input
    date_input = input("  Date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date_input:
        date_input = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("  Invalid date format. Please use YYYY-MM-DD.")
            return

    input
    try:
        amount = float(input("  Amount (₹): ").strip())
        if amount <= 0:
            print("  Amount must be greater than zero.")
            return
    except ValueError:
        print("  Please enter a valid number.")
        return

    print(f"  Categories: {', '.join(VALID_CATEGORIES)}")
    category = input("  Category: ").strip().lower()
    if category not in VALID_CATEGORIES:
        print(f"  '{category}' is not valid. Saving as 'other'.")
        category = "other"

    note = input("  Note (optional): ").strip()
    if not note:
        note = "-"

    expenses.append({
        "date": date_input,
        "amount": amount,
        "category": category,
        "note": note
    })

    print(f"\n  ✅ Expense of ₹{amount:.2f} added under '{category}'.")
    check_budget_warning()


def view_expenses():
    print("\n  [ All Expenses ]")
    divider()

    if not expenses:
        print("  No expenses recorded yet.")
        return

    print(f"  {'#':<4} {'Date':<13} {'Category':<12} {'Amount':>9}  {'Note'}")
    divider("·")

    for i, e in enumerate(expenses, start=1):
        print(f"  {i:<4} {e['date']:<13} {e['category']:<12} ₹{e['amount']:>8.2f}  {e['note']}")

    divider()
    print(f"  {'Total':>30}  ₹{total_spent():>8.2f}")
    check_budget_warning()


def show_total():
    print("\n  [ Total Spending Summary ]")
    divider()
    spent = total_spent()
    remaining = monthly_budget - spent

    print(f"  Monthly Budget  :  ₹{monthly_budget:.2f}")
    print(f"  Total Spent     :  ₹{spent:.2f}")

    if remaining >= 0:
        print(f"  Remaining       :  ₹{remaining:.2f}")
    else:
        print(f"  Over Budget By  :  ₹{abs(remaining):.2f}")

    check_budget_warning()

def highest_category():
    print("\n  [ Spending by Category ]")
    divider()

    if not expenses:
        print("  No expenses to analyse yet.")
        return

    category_totals = {}
    for e in expenses:
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    sorted_cats = sorted(category_totals.items(), key=lambda x: x[1], reverse=True)
    top_cat, top_amount = sorted_cats[0]

    grand_total = total_spent()
    for cat, amt in sorted_cats:
        bar_length = int((amt / grand_total) * 30) if grand_total > 0 else 0
        bar = "█" * bar_length
        pct = (amt / grand_total) * 100 if grand_total > 0 else 0
        print(f"  {cat:<12} {bar:<32} ₹{amt:>8.2f}  ({pct:.1f}%)")

    divider()
    print(f"\n  🏆 Highest category: '{top_cat}' at ₹{top_amount:.2f}")


def set_budget():
    global monthly_budget
    print("\n  [ Set Monthly Budget ]")
    divider()
    print(f"  Current budget: ₹{monthly_budget:.2f}")

    try:
        new_budget = float(input("  Enter new monthly budget (₹): ").strip())
        if new_budget <= 0:
            print("  Budget must be greater than zero.")
            return
        monthly_budget = new_budget
        print(f"  ✅ Budget updated to ₹{monthly_budget:.2f}")
        check_budget_warning()
    except ValueError:
        print("  Invalid input. Budget not changed.")


def show_menu():
    print("\n" + "═" * 50)
    print("       💰 Student Expense Tracker")
    print("═" * 50)
    print("  1. Add an expense")
    print("  2. View all expenses")
    print("  3. Total amount spent")
    print("  4. Highest spending category")
    print("  5. Set monthly budget")
    print("  6. Exit")
    print("─" * 50)


def main():
    print("\n  Welcome! 3 sample expenses are pre-loaded.")
    print("  Your monthly budget is set to ₹1500.00.")

    while True:
        show_menu()
        choice = input("  Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            highest_category()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            print("\n  Goodbye! Keep tracking those expenses. 👋\n")
            break
        else:
            print("\n  Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
