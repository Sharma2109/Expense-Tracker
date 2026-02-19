import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import os
from datetime import datetime

FILE = "expenses.csv"

# Initialize CSV file
def initialize():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
        df.to_csv(FILE, index=False)

# Add expense
def add_expense():
    print("\n--- Add New Expense ---")
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")
    category = input("Category (Food/Travel/Shopping/Bills/etc): ").strip()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("❌ Invalid amount! Please enter a number.")
        return
    description = input("Description: ")

    new_data = pd.DataFrame([[date, category, amount, description]],
                            columns=["Date", "Category", "Amount", "Description"])
    new_data.to_csv(FILE, mode='a', header=False, index=False)
    print("✔ Expense added successfully!")

# View all expenses
def view_expenses():
    df = pd.read_csv(FILE)
    if df.empty:
        print("No expenses recorded yet.")
        return
    print("\n--- All Expenses ---")
    print(tabulate(df, headers="keys", tablefmt="fancy_grid"))

# Total spending
def total_expenses():
    df = pd.read_csv(FILE)
    if df.empty:
        print("No expenses found.")
        return
    total = df["Amount"].sum()
    print(f"\n💰 Total Money Spent: {total:.2f}")

# Filter by category
def filter_by_category():
    df = pd.read_csv(FILE)
    category = input("Enter category to filter: ").strip()
    filtered = df[df["Category"].str.lower() == category.lower()]
    if filtered.empty:
        print("No expenses found for this category.")
    else:
        print(f"\n--- Expenses in '{category}' ---")
        print(tabulate(filtered, headers="keys", tablefmt="fancy_grid"))

# Plot expenses by category
def plot_expenses():
    df = pd.read_csv(FILE)
    if df.empty:
        print("No data to plot.")
        return
    summary = df.groupby("Category")["Amount"].sum()
    if summary.empty:
        print("No expenses to display.")
        return
    # Plot Pie Chart
    plt.figure(figsize=(7,7))
    summary.plot.pie(autopct='%1.1f%%', startangle=90, shadow=True)
    plt.title("Expenses by Category")
    plt.ylabel("")
    plt.show()

# Menu
def menu():
    initialize()
    while True:
        print("\n===== EXPENSE TRACKER (WITH GRAPHS) =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spending")
        print("4. Filter by Category")
        print("5. Plot Expenses by Category")
        print("6. Exit")

        choice = input("Select an option (1–6): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            filter_by_category()
        elif choice == "5":
            plot_expenses()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
