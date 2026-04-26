# main.py - Main ATM interface
from operation import display_balance, deposit, withdraw, show_statement  # Import operations
from utils import print_with_emoji  # Import utility
def main():  # Main function
    while True:  # Infinite loop
        print("\n🏦 ATM Menu:")  # Menu header
        print("1. Display Balance")  # Option 1
        print("2. Deposit Money")  # Option 2
        print("3. Withdraw Money")  # Option 3
        print("4. Show Statement")  # Option 4
        print("5. Exit")  # Option 5
        choice = input("Choose an option: ")  # Get choice
        if choice == '1':  # If 1
            display_balance()  # Call display
            input("Press Enter to continue...")  # Wait for user
        elif choice == '2':  # If 2
            try:  # Try to get amount
                amount = float(input("Enter deposit amount: "))  # Get amount
                if amount <= 0:  # Check positive
                    print_with_emoji("Amount must be positive!", "⚠️")  # Error
                else:  # If valid
                    deposit(amount)  # Call deposit
            except ValueError:  # If not number
                print_with_emoji("Invalid amount! Please enter a number.", "❌")  # Error
        elif choice == '3':  # If 3
            try:  # Try to get amount
                amount = float(input("Enter withdraw amount: "))  # Get amount
                if amount <= 0:  # Check positive
                    print_with_emoji("Amount must be positive!", "⚠️")  # Error
                else:  # If valid
                    withdraw(amount)  # Call withdraw
            except ValueError:  # If not number
                print_with_emoji("Invalid amount! Please enter a number.", "❌")  # Error
        elif choice == '4':  # If 4
            show_statement()  # Call statement
        elif choice == '5':  # If 5
            print_with_emoji("Thank you for using ATM!", "👋")  # Goodbye
            break  # Exit loop
        else:  # Invalid
            print_with_emoji("Invalid choice!", "⚠️")  # Error
if __name__ == "__main__":  # If run directly
    main()  # Call main