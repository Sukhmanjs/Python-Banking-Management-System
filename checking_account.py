# Import Decimal for accurate monetary calculations
from decimal import Decimal

# Import our abstract parent class
from bank_account import BankAccount


# Define CheckingAccount as a subclass of BankAccount
class CheckingAccount(BankAccount):

    # Initialize a checking account with an overdraft limit
    def __init__(self, account_number, account_holder, initial_balance=0, overdraft_limit=500):

        # Initialize the common attributes using the parent constructor
        super().__init__(account_number, account_holder, initial_balance)

        # Convert the overdraft limit into Decimal
        limit = Decimal(str(overdraft_limit))

        # Reject invalid or negative overdraft limits
        if not limit.is_finite() or limit < 0:
            raise ValueError("Overdraft limit must be non-negative and finite.")

        # Store the overdraft limit as a private attribute
        self.__overdraft_limit = limit

    # Override the abstract withdraw method
    def withdraw(self, amount):

        # Convert the withdrawal amount into Decimal
        amount = Decimal(str(amount))

        # Check whether the withdrawal amount is valid
        if not amount.is_finite() or amount <= 0:

            # Raise an error for invalid amounts
            raise ValueError("Withdrawal amount must be positive and finite.")

        # Calculate the maximum amount available for withdrawal
        available_funds = self.balance + self.__overdraft_limit

        # Check whether the withdrawal exceeds available funds
        if amount > available_funds:

            # Raise an error if the overdraft limit would be exceeded
            raise ValueError("Withdrawal exceeds available funds and overdraft limit.")

        # Deduct the withdrawal amount from the account balance
        self._deduct_balance(amount)

        # Return the updated account balance
        return self.balance