from operations.bank import Bank

from utils.exceptions import InsufficientFundsError, NonExistingAccountError

def menu():
    print("\nWelcome to the Bank Management System")
    print("1. Add Client")
    print("2. Create Account")
    print("3. Access Account")
    print("4. Exit")
    
    return input("Please select an option: ").strip()

def account_menu(bank: Bank):
    
    try: 
        account_id = int(input("Enter the account ID: "))
        
        account = bank.get_account(account_id)
        
        while True:
            
            print(f"\n--- Transaction History --- Account: {account._account_id} ---")
            print(f"Name: {account._account_holder} | Balance: R${account.balance:.2f}")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. View Statement")
            print("4. Return to Main Menu")
            
            selection = input("Please select an option: ").strip()
                       
            if selection == "1":
                amount = float(input("Enter amount to deposit: "))
                account.deposit(amount)
                
            elif selection == "2":
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    account.withdraw(amount)
                except InsufficientFundsError as e:
                    print(f"Error: {e}")
                    
            elif selection == "3":
                account.transaction_history()
            
            elif selection == "4":
                break
                  
            else:
                print("Invalid selection. Please try again.")
                
                
    except NonExistingAccountError as e:
        print(f"Error: {e}")
    
    except ValueError:
        print("Invalid input. Please enter a valid account ID.")    
                    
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
            client = bank._clients.get(cpf)
            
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
                          