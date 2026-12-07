from abc import ABC, abstractmethod
from datetime import datetime
from utils.execptions import InsufficientFundsError

class Account(ABC):
    """Abstract base class representing a bank account."""
    
    _total_accounts = 0  # Class variable to keep track of the total number of accounts

    def __init__(self, account_number: int, account_holder: str):
        
        # account number (protected attribute)
        self._account_number = account_number
        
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
    
    def withdraw(self, amount: float):
        """Abstract method to withdraw a specified amount from the account. Must be implemented by subclasses."""
        pass
    
    def transaction_history(self):
        """Return the transaction history of the account."""
        print(f"Transaction History for Account {self._account_number}:")
        print(f"Account Holder: {self._account_holder}")
        print(f"Current Balance: ${self.balance:.2f}")
        print("Transactions:")
        
        if not self.history:
            print("No transactions yet.")
            
        for data, transaction in self.history:
            print(f"{data.strftime('%Y-%m-%d %H:%M:%S')}: {transaction}")
        print("----------------------------------------------------\n")