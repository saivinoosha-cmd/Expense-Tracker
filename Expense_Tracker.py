import csv
from datetime import datetime

FILENAME = "expenses.csv"

def show_menu():
    print("\n==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Filter by Date")
    print("5. Exit")

def initialize_file():
    try:
        with open(FILENAME, mode="r"):
            pass
    except FileNotFoundError:
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])

def main():
    initialize_file()
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            filter_by_date()
        elif choice == "5":
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Placeholder functions (we'll fill these step by step)
def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (Food, Travel, etc.): ").strip().title()
    if category.strip() == "":
        print("Category cannot be empty.")
        return
    description = input("Enter description: ")

    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])

    print("Expense added successfully!")


def view_expenses():
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip header

            print("\nDate         Amount   Category     Description")
            print("------------------------------------------------")

            has_data = False
            for row in reader:
                if row:
                    date, amount, category, description = row
                    print(f"{date:<12} {amount:<8} {category:<12} {description}")
                    has_data = True

            if not has_data:
                print("No expenses to display.")

    except FileNotFoundError:
        print("No expenses found. Please add an expense first.")


def category_summary():
    summary = {}

    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip header
            for row in reader:
                if row:
                    _, amount, category, _ = row
                    amount = float(amount)
                    category = category.title()
                    summary[category] = summary.get(category, 0) + amount

        if not summary:
            print("No expenses found.")
            return

        print("\nCategory-wise Expense Summary")
        print("-----------------------------")
        for category, total in summary.items():
            print(f"{category}: {total}")

    except FileNotFoundError:
        print("No expenses found. Please add an expense first.")


def filter_by_date():
    search_date = input("Enter date to filter (YYYY-MM-DD) or press Enter for today: ")
    if search_date == "":
        search_date = datetime.today().strftime("%Y-%m-%d")


    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            next(reader, None)  # skip header

            print("\nDate         Amount   Category     Description")
            print("------------------------------------------------")

            found = False
            for row in reader:
                if row:
                    date, amount, category, description = row
                    if date == search_date:
                        print(f"{date:<12} {amount:<8} {category:<12} {description}")
                        found = True

            if not found:
                print("No expenses found for this date.")

    except FileNotFoundError:
        print("No expenses found. Please add an expense first.")



if __name__ == "__main__":
    main()

# File handling with CSV
# Input validation
# Default date handling
# Case-insensitive categories
# Category-wise analysis
# Date-wise filtering
# Clean formatting & modular code