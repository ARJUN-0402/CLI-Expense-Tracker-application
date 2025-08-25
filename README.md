# CLI Expense Tracker

A simple command-line expense tracking application that stores expenses in a CSV file and provides spending summaries.

## Features

- Add expenses with date, description, category, and amount
- View all recorded expenses
- See total amount spent
- View spending breakdown by category
- Data stored in CSV format for easy access and portability

## Requirements

- Python 3.x

## Usage

1. Run the application:
   ```
   python expense_tracker.py
   ```

2. Use the menu options to:
   - Add new expenses
   - View all expenses
   - See spending summary (total and by category)
   - Exit the application

## Data Storage

Expenses are stored in `expenses.csv` in the same directory as the script. The CSV file has the following columns:
- Date: YYYY-MM-DD format
- Description: What the expense was for
- Category: Type of expense (e.g., Food, Transport, Entertainment)
- Amount: Cost in dollars

## Menu Options

1. **Add Expense**: Enter details for a new expense
2. **View All Expenses**: Display all recorded expenses in a table
3. **Show Summary**: View total spending and breakdown by category
4. **Exit**: Close the application

## Example

```
Expense Tracker
1. Add Expense
2. View All Expenses
3. Show Summary
4. Exit

Enter your choice (1-4): 1
Enter date (YYYY-MM-DD) or press Enter for today: 
Enter description: Groceries
Enter category: Food
Enter amount: 45.67
Expense added successfully!