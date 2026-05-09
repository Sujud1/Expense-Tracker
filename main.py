import json
import os

FILE = "expenses.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    category = input("Category (food/transport/entertainment/other): ")
    expenses.append({"name": name, "amount": amount, "category": category})
    save_expenses(expenses)
    print("Saved successfully!")

def show_all(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print("\n--- All Expenses ---")
    for i, e in enumerate(expenses, 1):
        print(f"{i}. {e['name']} | {e['amount']} | {e['category']}")

def summary(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    totals = {}
    for e in expenses:
        totals[e['category']] = totals.get(e['category'], 0) + e['amount']
    print("\n--- Summary by Category ---")
    for cat, total in totals.items():
        print(f"{cat}: {total}")
    print(f"Total: {sum(totals.values())}")

def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. Show all expenses")
        print("3. Summary")
        print("4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_all(expenses)
        elif choice == "3":
            summary(expenses)
        elif choice == "4":
            break

main()