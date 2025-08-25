import csv
import os


# Test the expense tracker functionality
def test_expense_tracker():
    EXPENSES_FILE = "expenses.csv"
    
    # Check if expenses.csv exists and display its contents
    if os.path.exists(EXPENSES_FILE):
        print("Current Expenses:")
        print("-" * 50)
        with open(EXPENSES_FILE, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
        
        # Calculate total
        total = 0
        categories = {}
        
        with open(EXPENSES_FILE, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            
            for row in reader:
                try:
                    amount = float(row[3])
                    total += amount
                    
                    category = row[2]
                    if category in categories:
                        categories[category] += amount
                    else:
                        categories[category] = amount
                except ValueError:
                    print(f"Invalid amount in row: {row}")
        
        print(f"\nTotal Spent: ${total:.2f}")
        print("\nCategory Breakdown:")
        print("-" * 30)
        for category, amount in categories.items():
            print(f"{category:<20} ${amount:>10.2f}")
    else:
        print("No expenses file found.")

if __name__ == "__main__":
    test_expense_tracker()