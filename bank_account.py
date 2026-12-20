# Import ABC to create an abstract base class
from abc import ABC, abstractmethod

# Import Decimal to represent money accurately
from decimal import Decimal


# Define an abstract class representing a bank account
class BankAccount(ABC):

    # Constructor that initializes a new bank account
    def __init__(self, account_number, account_holder, initial_balance=0):

        # Store the unique account number
        self.account_number = account_number

        # Store the account holder's name
        self.account_holder = account_holder

        # Convert the initial balance into Decimal for accurate calculations
        balance = Decimal(str(initial_balance))

        # Reject negative opening balances
        if not balance.is_finite() or balance < 0:
            raise ValueError("Initial balance must be a non-negative finite amount.")

        # Store the account balance as a private attribute
        self.__balance = balance

    # Define a read-only property for accessing the balance
    @property
    def balance(self):

        # Return the current account balance
        return self.__balance

    # Define a method for depositing money
    def deposit(self, amount):

        # Convert the deposit amount into Decimal
        amount = Decimal(str(amount))

        # Ensure the deposit amount is positive and finite
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Deposit amount must be positive and finite.")

        # Add the deposit amount to the account balance
        self.__balance += amount

        # Return the updated balance
        return self.__balance

    # Declare an abstract method for withdrawing money
    @abstractmethod
    def withdraw(self, amount):

        # Require child classes to implement their own withdrawal rules
        pass

    # Define a protected helper for updating the balance
    def _deduct_balance(self, amount):

        # Subtract the specified amount from the private balance
        self.__balance -= amount

    # Define a method to display account information
    def display_info(self):

        # Return formatted account information
        return (
            f"Account Number: {self.account_number}\n"
            f"Account Holder: {self.account_holder}\n"
            f"Balance: ${self.__balance:.2f}"
        )