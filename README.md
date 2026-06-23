# Expense Tracker

A simple command-line expense tracker built in Python. Lets you log expenses, view them, and see a quick spending summary — all saved locally in a JSON file.

## Features
- Add an expense (amount, category, note)
- View all saved expenses
- View total spending and spending broken down by category
- Handles invalid input (e.g. typing text instead of a number) without crashing
- Data persists between runs using a local JSON file

## How to run
python expense_tracker.py

You'll see a menu with 4 options: add an expense, view all expenses, view a summary, or exit.

## Example

Add expense
View all expenses
View summary
Exit

Choose an option: 1

Enter the Amount: 200

Enter the Category: food

Enter the Note: lunch

Saved.


## What I learned
- File I/O and reading/writing JSON in Python
- Basic object-oriented programming (classes)
- Exception handling for invalid user input
- Structuring a small program with separate functions for each responsibility

## Possible improvements
- Add date tracking per expense
- Filter expenses by category or date range
- Export summary to a CSV file