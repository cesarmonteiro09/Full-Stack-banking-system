#define Account_holder class for handling client-related operations

class Account_holder:
    
    def __init__(self, name: str, cpf: str):
        self.name = name
        self.cpf = cpf
        
        self.accounts = []  # List to hold the client's accounts
        
    def add_account(self, account):
        """Add an account to the client's list of accounts."""
        
        self.accounts.append(account)
    
    def __str__(self): 
        """Return a string representation of the client."""
        
        return f"Client Name: {self.name}, CPF: {self.cpf}"        