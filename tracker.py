# Project: Expense Tracker - Installment 6: every job a function
# Author: Bryan Kyle Dimpal
# Description: Refactors the expense tracker into functions and stores expenses in a list of dictionaries.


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
    print("Made by: Bryan Kyle Dimpal  |  Installment 6")
    print("=" * 40)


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
    """Prompt for an expense record, append it to expenses, and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every recorded expense in a numbered list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for entry in expenses:
        print(f"  {number}. {entry['item']} ({entry['category']}):\t${entry['amount']}")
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
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if over_budget:
        print(f"  Over budget by ${abs(left)}!")
    elif total > 0.9 * budget:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker interactive loop."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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
