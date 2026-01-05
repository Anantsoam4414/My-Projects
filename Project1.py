# Expense Tracker Project

expensesList = [] # list of expenses in form of dictionary
print("Welcome to Expense Tracker:  ")

while True:
    print("=====Menu=====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = input(" PLease Enter your choice (1-4): ")
    #Add Expense
    if choice == '1':
        date = input("Enter date (YYYY-MM-DD): ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        description = input("Enter description: ")

        expense = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }
        expensesList.append(expense)
        print("Expense added successfully!")
    #View All Expenses
    elif choice == '2':
        if not expensesList:
            print("No expenses to show.")
        else:
            for idx, expense in enumerate(expensesList):
                print(f"{idx + 1}. Date: {expense['date']}, Amount: {expense['amount']}, Category: {expense['category']}, Description: {expense['description']}")
    #View Total Kharcha
    elif choice == '3':
        total = 0 
        for expense in expensesList:
            total += expense['amount']
        print(f"Total Kharcha: {total}")
    #exit
    elif choice == '4':
        print("Exiting Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")