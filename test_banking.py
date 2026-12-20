# Import Python's built-in unit testing framework
import unittest

# Import Decimal for accurate monetary comparisons
from decimal import Decimal

# Import the classes we want to test
from bank import Bank
from savings_account import SavingsAccount
from checking_account import CheckingAccount


# Define a collection of automated banking tests
class TestBankingSystem(unittest.TestCase):

    # Prepare fresh objects before each test
    def setUp(self):

        # Create a new bank
        self.bank = Bank()

        # Create a savings account with $1,000
        self.savings = SavingsAccount("SA001", "Sukhmanjeet Singh", 1000)

        # Create a checking account with $2,000
        self.checking = CheckingAccount("CA001", "Sukhmanjeet Singh", 2000, 500)

        # Register the savings account
        self.bank.add_account(self.savings)

        # Register the checking account
        self.bank.add_account(self.checking)

    # Verify that deposits increase the account balance
    def test_deposit(self):

        # Deposit $500 into savings
        self.savings.deposit(500)

        # Check that the balance increased to $1,500
        self.assertEqual(self.savings.balance, Decimal("1500"))

    # Verify that withdrawals decrease the account balance
    def test_savings_withdrawal(self):

        # Withdraw $200 from savings
        self.savings.withdraw(200)

        # Check that the balance decreased to $800
        self.assertEqual(self.savings.balance, Decimal("800"))

    # Verify that savings accounts reject overdrafts
    def test_insufficient_funds(self):

        # Expect a ValueError when withdrawing too much money
        with self.assertRaises(ValueError):

            # Attempt to withdraw more than the available balance
            self.savings.withdraw(1500)

    # Verify that checking accounts allow permitted overdrafts
    def test_checking_overdraft(self):

        # Withdraw $2,300 using the checking account's overdraft allowance
        self.checking.withdraw(2300)

        # Verify that the resulting balance is negative $300
        self.assertEqual(self.checking.balance, Decimal("-300"))

    # Verify that transfers move money between accounts
    def test_transfer(self):

        # Transfer $300 from savings to checking
        self.bank.transfer("SA001", "CA001", 300)

        # Verify that savings decreased by $300
        self.assertEqual(self.savings.balance, Decimal("700"))

        # Verify that checking increased by $300
        self.assertEqual(self.checking.balance, Decimal("2300"))

    # Verify that duplicate account numbers are rejected
    def test_duplicate_account(self):

        # Expect a ValueError when adding an existing account
        with self.assertRaises(ValueError):

            # Attempt to register the same savings account again
            self.bank.add_account(self.savings)


# Run the tests when this file is executed directly
if __name__ == "__main__":

    # Discover and execute the tests in this file
    unittest.main()