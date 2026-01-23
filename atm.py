def atm_simulator():
    # Initial setup
    balance = 1000.00
    pin = "1234"
    attempts = 3

    print("--- Welcome to the Python ATM ---")

    # PIN Verification
    #while attempts > 0:
        #user_pin = input("Please enter your 4-digit PIN: ")
        #if user_pin == pin:
            #print("\nPIN Verified Successfully!")
            #break
        #else:
            #attempts -= 1
            #print(f"Incorrect PIN. Attempts remaining: {attempts}")
            #if attempts == 0:
                #print("Account locked. Please contact your bank.")
                #return

    # Main Transaction Loop
    while True:
        print("\n--- Main Menu ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        
        #choice = input("Select an option (1-4): ")
        choice = '1'

        if choice == '1':
            print(f"Your current balance is: ${balance:.2f}")
            break
        
        elif choice == '2':
            amount = float(int(input("Enter amount to deposit: ")))
            if amount > 0:
                balance += amount
                print(f"Successfully deposited ${amount:.2f}. New balance: ${balance:.2f}")
            else:
                print("Invalid amount. Please enter a positive value.")

        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))
            if amount > balance:
                print("Insufficient funds!")
            elif amount <= 0:
                print("Invalid amount. Please enter a positive value.")
            else:
                balance -= amount
                print(f"Successfully withdrew ${amount:.2f}. New balance: ${balance:.2f}")

        elif choice == '4':
            print("Thank you for using our ATM. Goodbye!")
            break
        
        else:
            print("Invalid selection. Please try again.")

# Run the simulator
if __name__ == "__main__":
    atm_simulator()
