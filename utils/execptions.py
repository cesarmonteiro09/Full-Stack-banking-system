class InsufficientFundsError(Exception):
    """Raised when an account has insufficient funds for a transaction."""
    
    def __init__(self, currrent_funds, withdrawal_amount, message= "Insufficient funds for this transaction."):
        self.currrent_funds = currrent_funds
        self.withdrawal_amount = withdrawal_amount
        self.message = message
        super().__init__(self.message)
        
class NonExistingAccountError(Exception):
        """Raised when an account does not exist."""
        
        def __init__(self, account_number, message= "The specified account does not exist or was not found."):
            self.account_number = account_number
            self.message = message
            super().__init__(self.message)    
    
            