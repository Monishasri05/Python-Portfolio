import csv
import os

FILE_NAME = "expenses.csv"


def add_expense():

    date = input("Enter date (DD-MM-YYYY): ")

    category = input("Enter category: ")

    amount = float(input("Enter amount: "))

    description = input("Enter description: ")

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(
                ["Date", "Category", "Amount", "Description"]
            )

        writer.writerow(
            [date, category, amount, description]
        )

    print("Expense added successfully!")


def view_expenses():

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:
            print(row)


def search_category():

    category = input("Enter category to search: ").lower()

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:

            if row[1].lower() == category:

                print(row)
                found = True

    if not found:
        print("No expenses in this category.")


def total_expenses():

    total = 0

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:
            total += float(row[2])

    print("Total Expenses: Rs.", total)


def category_summary():

    summary = {}

    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:

            category = row[1]

            amount = float(row[2])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    print("\nCATEGORY SUMMARY")

    for category, amount in summary.items():

        print(category, ":", amount)


while True:

    print("\n===== EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Category")
    print("4. Total Expenses")
    print("5. Category Summary")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_category()

    elif choice == "4":
        total_expenses()

    elif choice == "5":
        category_summary()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
