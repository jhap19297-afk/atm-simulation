# operation.py - ATM operations
from data import balance, transactions  # Import data
from utils import print_with_emoji  # Import utility
def display_balance():  # Function to display balance
    print_with_emoji(f"Your current balance is: ${balance}", "💰")
def deposit(amount):  # Function to deposit money
    global balance  # Use global balance
    balance += amount  # Add to balance
    transactions.append(f"Deposited ${amount}")  # Record transaction
    print_with_emoji(f"Deposited ${amount}. New balance: ${balance}", "💳")
def withdraw(amount):  # Function to withdraw money
    global balance  # Use global balance
    if amount > balance:  # Check if sufficient
        print_with_emoji("Insufficient funds!", "❌")
    else:  # If sufficient
        balance -= amount  # Subtract from balance
        transactions.append(f"Withdrew ${amount}")  # Record transaction
        print_with_emoji(f"Withdrew ${amount}. New balance: ${balance}", "💸")
def show_statement():  # Function to show statement
    print_with_emoji("Transaction Statement:", "📄")
    for t in transactions:  # Loop through transactions
        print(f"  - {t}")
    if not transactions:  # If no transactions
        print("  No transactions yet.")