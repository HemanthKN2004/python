def atm():
    balance = 10000  # Initial balance
    pin = 1234       # Default PIN

    print("Welcome to Simple ATM Machine")

    # PIN verification
    entered_pin = int(input("Enter your 4-digit PIN: "))
    if entered_pin != pin:
        print("Incorrect PIN. Try again.")
        return

    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            print(f"Your current balance is: ₹{balance}")

        elif choice == 2:
            amount = float(input("Enter amount to deposit: ₹"))
            balance += amount
            print(f"₹{amount} deposited successfully.")
            print(f"Updated balance: ₹{balance}")

        elif choice == 3:
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount %100==0:
                if balance < 500:

                    if  amount > balance:
                        print("Insufficient balance!")
                    else:
                        balance -= amount
                        print(f"₹{amount} withdrawn successfully.")
                        print(f"Remaining balance: ₹{balance}")
                else:
                    print("minimum balance required for yor account is 500")
                    print("you can withdraw only with in :",balance-500)
            else:
                print("invalid amount")

        elif choice == 4:
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a valid option.")

# Run the ATM program
atm()