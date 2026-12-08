from abc import ABC, abstractmethod
from datetime import datetime
from utils.exceptions import InsufficientFundsError

class Account(ABC):
    """Abstract base class representing a bank account."""
    
    _total_accounts = 0  # Class variable to keep track of the total number of accounts

    def __init__(self, account_id: int, account_holder: str):
        
        # account number (protected attribute)
        self._account_id = account_id
        
        # Refers to the account holder (protected attribute)
        self._account_holder = account_holder
        
        # balance of the account, it starts at 0 (protected attribute)
        self.balance = 0.0
        
        self.history = []  # List to hold the transaction history
        
        Account._total_accounts += 1  # Increment the total accounts count
        
        
    @property
    def current_balance(self):
        """Get the current balance of the account."""
        return self.balance    
    
    @classmethod
    def get_total_accounts(cls):
        """Get the total number of accounts created."""
        return cls._total_accounts
    
    def deposit(self, amount: float):
        """Deposit a specified amount into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        
        self.balance += amount
        self.history.append(f"Deposited: ${amount:.2f} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    @abstractmethod
    def withdraw(self, amount: float):
        """Abstract method to withdraw a specified amount from the account. Must be implemented by subclasses."""
        pass
    
    def transaction_history(self):
        """Return the transaction history of the account."""
        print(f"Transaction History for Account number: {self._account_id}")
        print(f"Account Holder: {self._account_holder}")
        print(f"Current Balance: ${self.balance:.2f}")
        print("Transactions:")
        
        if not self.history:
            print("No transactions yet.")
            
        for data, transaction in self.history:
            print(f"{data.strftime('%Y-%m-%d %H:%M:%S')}: {transaction}")
        print("----------------------------------------------------\n")
        
        
class CheckingAccount(Account):
    
    def __init__ (self, account_id: int, account_holder: str, overdraft_limit: float = 500.0):
        
        super().__init__(account_id, account_holder)
        
        self.overdraft_limit = overdraft_limit  # Overdraft limit for the checking account  
        
    def withdraw(self, amount: float):
        """Withdraw a specified amount from the checking account, considering the overdraft limit."""
        
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        
        if self.balance - amount < -self.overdraft_limit:
            raise InsufficientFundsError(self.balance, amount)
        
        self.balance -= amount
        self.history.append(f"Withdrew: ${amount:.2f} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    def deposit(self, amount: float):
        """Deposit a specified amount into the checking account."""
        
        super().deposit(amount)  # Call the deposit method from the base class
        
class SavingsAccount(Account):
    
    def __init__(self, account_id: int, account_holder: str, interest_rate: float = 0.02):
        
        super().__init__(account_id, account_holder)
        
        self.interest_rate = interest_rate  # Interest rate for the savings account
        
    def withdraw(self, amount: float):
        """Withdraw a specified amount from the savings account."""
        
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        
        if self.balance < amount:
            raise InsufficientFundsError(self.balance, amount)
        
        self.balance -= amount
        self.history.append(f"Withdrew: ${amount:.2f} on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    def deposit(self, amount: float):
        """Deposit a specified amount into the savings account."""
        
        super().deposit(amount)  # Call the deposit method from the base class        