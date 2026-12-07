from operations.bank import Bank

from utils.execptions import InsufficientFundsError, NonExistingAccountError

def menu():
    print("\nWelcome to the Bank Management System")
    print("1. Add Client")
    print("2. Create Account")
    print("3. Check Balance")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Exit")
    
    return input("Please select an option: ")

def account_menu(bank: Bank):
    
    try: 
        account_id = int(input("Enter the account ID: "))
        
        account = bank.get_account(account_id)
        
        while True:
            
            selection = menu()
            
            if selection == "1":
                name = input("Enter client name: ")
                cpf = input("Enter client CPF: ")
                bank.add_client(name, cpf)
            
            elif selection == "2":
                cpf = input("Enter client CPF: ")
                client = bank.clients.get(cpf)
                
                if not client:
                    print(f"No client found with CPF {cpf}.")
                    continue
                
                account_type = input("Enter account type (checking/savings): ")
                bank.create_account(client, account_type)
                
            elif selection == "3":
                print(f"Account ID: {account.account_id}, Balance: {account.balance}")  
            
            elif selection == "4":
                amount = float(input("Enter amount to deposit: "))
                account.deposit(amount)
                print(f"Deposited {amount}. New balance: {account.balance}")
            
            elif selection == "5":
                amount = float(input("Enter amount to withdraw: "))
                
                try:
                    account.withdraw(amount)
                    print(f"Withdrew {amount}. New balance: {account.balance}")
                except InsufficientFundsError as e:
                    print(e)         
            
            elif selection == "6":
                print("Exiting the system. Goodbye!")
                break  
            
            else:
                print("Invalid selection. Please try again.")
                
def main():
    
    bank = Bank("Py Digital Bank")
    
    while True:
        
        selection = menu()
        
        if selection == "1":
            name = input("Enter client name: ")
            cpf = input("Enter client CPF: ")
            bank.add_client(name, cpf)
        
        elif selection == "2":
            cpf = input("Enter client CPF: ")
            client = bank.clients.get(cpf)
            
            if not client:
                print(f"No client found with CPF {cpf}.")
                continue
            
            account_type = input("Enter account type (checking/savings): ")
            bank.create_account(client, account_type)    
            
        elif selection == "3":
            account_menu(bank)
        
        elif selection == "4":    
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")
            
                
if __name__ == "__main__":
    main()
                          