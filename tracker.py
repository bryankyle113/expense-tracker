# Project: Expense Tracker - Installment 7: remembers and never crashes
# Author: Bryan Kyle Dimpal
# Description: Adds input cleaning, currency formatting, CSV persistence, and error handling.


def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("\t" + " " * 5 + "EXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye message and installment footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Bryan Kyle Dimpal  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                clean_line = line.strip()
                if clean_line == "":
                    continue
                parts = clean_line.split(",")
                item = parts[0]
                amount = float(parts[1])
                category = parts[2]
                expenses.append({"item": item, "amount": amount, "category": category})
    except FileNotFoundError:
        print("No saved expenses yet.")
        return []
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for entry in expenses:
            file.write(f"{entry['item']},{entry['amount']},{entry['category']}\n")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message for a given amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Prompt for a cleaned expense record, save it, and print its size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every recorded expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for entry in expenses:
        print(f"  {number}. {entry['item']} ({entry['category']}):\t${entry['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Compute and print expense count, totals, and budget verdict."""
    subtotal = 0.0
    count = len(expenses)
    for entry in expenses:
        subtotal += entry["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${abs(left):.2f}!")
    elif total > 0.9 * budget:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker interactive loop."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
