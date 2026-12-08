# 🏦 Full Stack Banking System (Python)

A command-line banking system built in Python to practice **Object-Oriented Programming (OOP)** concepts such as abstraction, inheritance, encapsulation, polymorphism and custom exceptions.

## ✨ Features

- Register clients (name + CPF)
- Create **Checking** or **Savings** accounts for a client
- Deposit and withdraw money
- Checking accounts with an **overdraft limit** (default R$ 500.00)
- Savings accounts with an **interest rate** attribute (default 2%)
- Transaction history for each account
- Custom exceptions for insufficient funds and non-existing accounts

## 🧠 OOP Concepts Applied

| Concept | Where |
|---|---|
| Abstraction | `Account` is an abstract base class (`ABC`) with the abstract method `withdraw()` |
| Inheritance | `CheckingAccount` and `SavingsAccount` inherit from `Account` |
| Polymorphism | Each account type implements its own `withdraw()` rule |
| Encapsulation | Protected attributes (`_account_id`, `_account_holder`, `_clients`, `_accounts`) |
| Class variables / methods | `_total_accounts` and `get_total_accounts()` |
| Properties | `current_balance` and `clients` |
| Custom exceptions | `InsufficientFundsError`, `NonExistingAccountError` |

## 📁 Project Structure

```
full-stack-banking-system-py/
├── banking_project.py      # Entry point with the interactive menu
├── entities/
│   ├── __init__.py
│   ├── account.py          # Account, CheckingAccount, SavingsAccount
│   └── client.py           # Account_holder
├── operations/
│   ├── __init__.py
│   └── bank.py             # Bank (manages clients and accounts)
├── utils/
│   ├── __init__.py
│   └── exceptions.py       # Custom exceptions
├── .gitignore
├── LICENSE
└── README.md
```

## 🚀 Getting Started

### Requirements

- Python 3.10 or higher (developed with Python 3.12)
- No external libraries needed — only the Python standard library

### Running

```bash
git clone https://github.com/cesarmonteiro09/full-stack-banking-system-py.git
cd full-stack-banking-system-py
python3 banking_project.py
```

## 💻 Usage Example

```
Welcome to the Bank Management System
1. Add Client
2. Create Account
3. Access Account
4. Exit
Please select an option: 1
Enter client name: cesar
Enter client CPF: 12345678900
Client cesar with CPF 12345678900 added successfully.

Please select an option: 2
Enter client CPF: 12345678900
Enter account type (checking/savings): checking
Checking account with ID 13 created for client cesar.

Please select an option: 3
Enter the account ID: 13

--- Transaction History --- Account: 13 ---
Name: cesar | Balance: R$0.00
1. Deposit
2. Withdraw
3. View Statement
4. Return to Main Menu
```

## 🗺️ Roadmap

- [x] Apply interest to savings accounts
- [ ] Transfers between accounts
- [ ] Persist data (JSON or SQLite)
- [ ] Unit tests with `pytest`
- [ ] REST API (FastAPI) and web front-end

## 🤝 Contributing

Contributions are welcome! Open an issue or submit a pull request.

This project uses [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `refactor:`...).

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Cesar Monteiro** — [@cesarmonteiro09](https://github.com/cesarmonteiro09)


