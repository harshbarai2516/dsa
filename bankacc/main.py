from bank import Bank



bank = Bank()


while True:

    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transfer")
    print("6. View Transactions")
    print("7. Exit")

    choice = input("Enter Choice: ")

    try:
        if choice == 1:
            name = input("Name: ")
            amount = float(input("Initial Deposit: "))
            account = bank.create_account(name, amount)
            print("Account Number: ", account.account_number)

        elif choice in ["2" , "3" , "4" , "5" , "6"]:

            acc_no
