import json
class Expense:
    def __init__(self, amount, category, note):
        self.amount = amount
        self.category = category
        self.note = note
def user_input():
    amount = float(input("Enter the Amount You Spend:"))
    category = input("Enter the Category:")
    note = input("Enter the Note:")
    return Expense(amount, category, note)
def add_expense(new_expense):
    try:
        with open('expenses.json','r') as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []
    with open('expenses.json','w') as file:
        data.append({'amount': new_expense.amount, 'category': new_expense.category, 'note': new_expense.note})
        json.dump(data,file)
def view_expenses():
    with open("expenses.json", "r") as file:
        data = json.load(file)
        for expense in data:
            print(f"Amount:{expense['amount']} | Category: {expense['category']} |Note: {expense['note']}")
def quick_Summary():
    with open('expenses.json') as file:
        data = json.load(file)
    total_expense = sum(expense['amount'] for expense in data)
    print(f"Total Expenses: {total_expense}")

def main():
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Quick Summary")
        print("4. Exit")
        choice = input("Enter your choice:")
        if choice == '1':
            new_expense = user_input()
            add_expense(new_expense)
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            quick_Summary()
        elif choice == '4':
            break
        else:
            print("Invalid Choice! Please try again.")
main()