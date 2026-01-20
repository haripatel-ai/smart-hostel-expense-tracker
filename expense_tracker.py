import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def add_expense(amount, category, note=""):
    date = datetime.now().strftime("%Y-%m-%d")
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, note])
    print("✅ Expense added successfully!")

def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            print("\nDate       Amount   Category   Note")
            print("-" * 40)
            for row in reader:
                print(f"{row[0]}  {row[1]}   {row[2]}   {row[3]}")
    except FileNotFoundError:
        print("No expenses found.")

def expense_summary():
    summary = {}
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                category = row[2]
                amount = float(row[1])
                summary[category] = summary.get(category, 0) + amount

        print("\n📊 Expense Summary:")
        for cat, total in summary.items():
            print(f"{cat}: ₹{total}")
    except FileNotFoundError:
        print("No data available.")

def menu():
    while True:
        print("\n--- Smart Hostel Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category (Food/Travel/etc): ")
            note = input("Enter note (optional): ")
            add_expense(amount, category, note)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_summary()

        elif choice == "4":
            print("Exiting... 👋")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()