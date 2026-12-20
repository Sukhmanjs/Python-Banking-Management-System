# Import the BankAccount class for type checking
from bank_account import BankAccount


# Define a Bank class that manages multiple accounts
class Bank:

    # Initialize the bank with an empty account collection
    def __init__(self):

        # Store accounts in a dictionary using account numbers as keys
        self.__accounts = {}

    # Register a new bank account
    def add_account(self, account):

        # Ensure the provided object is a BankAccount instance
        if not isinstance(account, BankAccount):

            # Reject objects that are not bank accounts
            raise TypeError("Only BankAccount objects can be registered.")

        # Check whether the account number already exists
        if account.account_number in self.__accounts:

            # Prevent duplicate account numbers
            raise ValueError("Account number already exists.")

        # Store the account using its account number
        self.__accounts[account.account_number] = account

    # Retrieve an account using its account number
    def get_account(self, account_number):

        # Look up the account in the dictionary
        account = self.__accounts.get(account_number)

        # Check whether the account exists
        if account is None:

            # Raise an error when the account cannot be found
            raise ValueError("Account not found.")

        # Return the matching account object
        return account

    # Retrieve all registered accounts
    def get_all_accounts(self):

        # Return a list of all stored account objects
        return list(self.__accounts.values())
        # Transfer money between two registered bank accounts
    def transfer(self, from_account_number, to_account_number, amount):

        # Import Decimal to handle monetary values accurately
        from decimal import Decimal

        # Convert the transfer amount into a Decimal
        amount = Decimal(str(amount))

        # Reject invalid, zero, or negative transfer amounts
        if not amount.is_finite() or amount <= 0:

            # Raise an error for invalid transfer amounts
            raise ValueError("Transfer amount must be positive and finite.")

        # Prevent transfers to the same account
        if from_account_number == to_account_number:

            # Raise an error when both account numbers match
            raise ValueError("Cannot transfer money to the same account.")

        # Retrieve the account sending the money
        sender = self.get_account(from_account_number)

        # Retrieve the account receiving the money
        receiver = self.get_account(to_account_number)

        # Withdraw money from the sender using its withdrawal rules
        sender.withdraw(amount)

        # Deposit the withdrawn money into the receiving account
        receiver.deposit(amount)

        # Return a confirmation message
        return f"Successfully transferred ${amount:.2f}."

    