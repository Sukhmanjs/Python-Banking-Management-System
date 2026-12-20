# Import the Bank class to manage accounts
from bank import Bank

# Import the SavingsAccount class
from savings_account import SavingsAccount

# Import the CheckingAccount class
from checking_account import CheckingAccount


# Create a Bank object to manage our accounts
bank = Bank()

# Create a savings account with an initial balance of $1,000
savings = SavingsAccount("SA001", "Sukhmanjeet Singh", 1000)

# Create a checking account with an initial balance of $2,000
checking = CheckingAccount("CA001", "Sukhmanjeet Singh", 2000, 500)

# Register the savings account with our bank
bank.add_account(savings)

# Register the checking account with our bank
bank.add_account(checking)


# ---------------- DISPLAY ALL ACCOUNTS ----------------

# Retrieve all registered bank accounts
accounts = bank.get_all_accounts()

# Loop through each account
for account in accounts:

    # Display the account type
    print(f"\nAccount Type: {type(account).__name__}")

    # Display the account information
    print(account.display_info())


# ---------------- FIND ACCOUNT BY NUMBER ----------------

# Retrieve the savings account using its account number
found_account = bank.get_account("SA001")

# Display the account holder's name
print("\nFound Account:", found_account.account_holder)


# ---------------- TEST DUPLICATE PREVENTION ----------------

# Attempt to register the same account again
try:

    # Add an account with an existing account number
    bank.add_account(savings)

# Catch the error raised for duplicate accounts
except ValueError as error:

    # Display the validation error
    print("\nDuplicate Account Test:", error)

# ---------------- TEST MONEY TRANSFER ----------------

# Display account balances before transferring money
print("\nBefore Transfer:")

# Display the savings account balance
print(f"Savings Balance: ${savings.balance:.2f}")

# Display the checking account balance
print(f"Checking Balance: ${checking.balance:.2f}")

# Transfer $300 from savings to checking
print(bank.transfer("SA001", "CA001", 300))

# Display account balances after transferring money
print("\nAfter Transfer:")

# Display the updated savings balance
print(f"Savings Balance: ${savings.balance:.2f}")

# Display the updated checking balance
print(f"Checking Balance: ${checking.balance:.2f}")