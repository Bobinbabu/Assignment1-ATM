# Bank ATM Console Application
# --------------------------------------------------------------------------------------->

balance = 20000.0

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Your current balance is: Rs.", balance)

    elif choice == "2":
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance = balance + amount
            print("Rs.", amount, "deposited successfully.")
            print("Updated balance: Rs.", balance)
        else:
            print("Invalid amount. Deposit must be greater than 0.")

    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid amount. Withdrawal must be greater than 0.")
        elif amount > balance:
            print("Insufficient balance! Your balance is Rs.", balance)
        else:
            balance = balance - amount
            print("Rs.", amount, "withdrawn successfully.")
            print("Remaining balance: Rs.", balance)

    elif choice == "4":
        print("Thank you for using our ATM.")
        break

    else:
        print("Invalid choice. Please select a number between 1 and 4.")