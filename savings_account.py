# Import Decimal to handle monetary values accurately
from decimal import Decimal

# Import our parent BankAccount class
from bank_account import BankAccount


# Create SavingsAccount as a subclass of BankAccount
class SavingsAccount(BankAccount):

    # Override the abstract withdraw method from BankAccount
    def withdraw(self, amount):

        # Convert the withdrawal amount into a Decimal
        amount = Decimal(str(amount))

        # Check whether the withdrawal amount is positive and finite
        if not amount.is_finite() or amount <= 0:

            # Raise an error for invalid withdrawal amounts
            raise ValueError("Withdrawal amount must be positive and finite.")

        # Check whether the account has sufficient funds
        if amount > self.balance:

            # Raise an error when the withdrawal exceeds the balance
            raise ValueError("Insufficient funds.")

        # Deduct the withdrawal amount using the parent's protected method
        self._deduct_balance(amount)

        # Return the updated account balance
        return self.balance