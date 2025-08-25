import csv
import os
from datetime import datetime

EXPENSES_FILE = "expenses.csv"

def initialize_expenses_file():
    """Create the expenses CSV file with headers if it doesn't exist."""
    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Description", "Category", "Amount"])

def add_expense():
    """Add a new expense to the CSV file."""
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    description = input("Enter description: ").strip()
    category = input("Enter category: ").strip()
    
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")
    
    with open(EXPENSES_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, description, category, amount])
    
    print("Expense added successfully!")

def view_expenses():
    """Display all recorded expenses."""
    if not os.path.exists(EXPENSES_FILE):
        print("No expenses recorded yet.")
        return
    
    print("\nAll Expenses:")
    print("-" * 60)
    with open(EXPENSES_FILE, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)  # Skip header
        print(f"{header[0]:<12} {header[1]:<20} {header[2]:<15} {header[3]:<10}")
        print("-" * 60)
        
        for row in reader:
            print(f"{row[0]:<12} {row[1]:<20} {row[2]:<15} ${row[3]:<10}")

def calculate_total():
    """Calculate and display the total amount spent."""
    if not os.path.exists(EXPENSES_FILE):
        print("No expenses recorded yet.")
        return 0
    
    total = 0
    with open(EXPENSES_FILE, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        
        for row in reader:
            try:
                total += float(row[3])
            except ValueError:
                print(f"Invalid amount in row: {row}")
    
    return total

def category_breakdown():
    """Show spending by category."""
    if not os.path.exists(EXPENSES_FILE):
        print("No expenses recorded yet.")
        return
    
    categories = {}
    with open(EXPENSES_FILE, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        
        for row in reader:
            category = row[2]
            try:
                amount = float(row[3])
                if category in categories:
                    categories[category] += amount
                else:
                    categories[category] = amount
            except ValueError:
                print(f"Invalid amount in row: {row}")
    
    print("\nCategory Breakdown:")
    print("-" * 30)
    for category, amount in categories.items():
        print(f"{category:<20} ${amount:>10.2f}")

def show_summary():
    """Show total spending and category breakdown."""
    total = calculate_total()
    print(f"\nTotal Spent: ${total:.2f}")
    category_breakdown()

def main():
    """Main function to run the expense tracker."""
    initialize_expenses_file()
    
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Summary")
        print("4. Exit")
        
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
        except EOFError:
            print("\nExiting program.")
            break
        
        if choice == "1":
            try:
                add_expense()
            except EOFError:
                print("\nOperation cancelled. Returning to menu.")
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()