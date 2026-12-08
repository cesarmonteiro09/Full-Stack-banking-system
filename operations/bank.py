from entities.client import Account_holder

from entities.account import Account, CheckingAccount, SavingsAccount

from utils.exceptions import NonExistingAccountError

class Bank:
    
    def __init__(self, name: str):
        
        self.name = name
        
        self._clients = {}  # key: CPF, value: Account_holder instance  
        
        self._accounts = {}  # key: account ID, value: Account instance
        
    @property
    def clients(self):
        """Return a list of all clients in the bank."""
        
        return self._clients
        
    def add_client(self, name: str, cpf: str) -> Account_holder:
        """Add a new client to the bank."""
        
        if cpf in self._clients:
            raise ValueError(f"Client with CPF {cpf} already exists.")
        
        new_client = Account_holder(name, cpf)
        self._clients[cpf] = new_client
        
        print(f"Client {name} with CPF {cpf} added successfully.")
        
        return new_client
    
    def create_account(self, client: Account_holder, type: str) -> Account:
        """Create a new account for the given client."""
        
        account_id =  Account.get_total_accounts() + 13  # Generate a new account ID
        
        if type.lower() == "checking":
            new_account = CheckingAccount(account_id, client.name)
            
        elif type.lower() == "savings":
            new_account = SavingsAccount(account_id, client.name)
                
        else:
            raise ValueError("Account type must be either 'checking' or 'savings'.")
            return None
        
        self._accounts[account_id] = new_account
        
        client.add_account(new_account)  # Add the account to the client's list of accounts
        print(f"{type.capitalize()} account with ID {account_id} created for client {client.name}.")
        
        return new_account
    
    def get_account(self, account_id: int) -> Account:
        """Retrieve an account by its ID."""
        
        account = self._accounts.get(account_id)
        
        if not account:
            raise NonExistingAccountError(account_id)
        
        return account