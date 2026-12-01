expense = []

while True:
    print("Personal Expense Tracker")
    print("1) Add Expense")
    print("2) View Expenses")
    print("3) View Total")
    print("4) Exit")

    option = input("Choose your option: ")

    if option == "1":
        item = input("What did you spend on? ")
        amount = float(input("Amount: "))
        category = input("Category: ")
        expense.append([item, amount, category])

    elif option == "2":
        print("Item | Amount | Category")
        for e in expense:
            print(e[0], "|", e[1], "|", e[2])

    elif option == "3":
        total = 0
        for e in expense:
            total += e[1]
        print("Total:", total)

    elif option == "4":
        break

    else:
        print("Invalid option, choose 1 to 4")