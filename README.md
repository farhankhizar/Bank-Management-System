# Bank Management System

A menu-driven **Bank Management System** built with **Python and Object-Oriented Programming**. It allows users to create accounts, deposit and withdraw money, check balances, update account information, and delete accounts, with all data persisted in a JSON file.

This project was built as a beginner-friendly, portfolio-ready application that demonstrates clean class design, file handling, and input validation using only core Python.

---

## Features

- **Create Account** — with name, age, email, and a 4-digit PIN
- **Deposit Money** — with amount validation
- **Withdraw Money** — with insufficient balance checks
- **Check Balance** — quickly view your current balance
- **Show Account Details** — view all stored information for an account
- **Update Account Information** — change name, email, or PIN (leave blank to keep current value)
- **Delete Account** — with a confirmation prompt before removal
- **Total Accounts** — see how many accounts exist in the system
- Automatic **JSON file loading and saving** on every change
- Handles missing, empty, or corrupted data files gracefully
- Randomly generated, unique account numbers
- Clear success and error messages throughout

---

## Technologies Used

- **Language:** Python 3
- **Modules:** `json`, `random`, `string`, `pathlib` (all built into Python)
- **Concepts:** Object-Oriented Programming, File Handling, Exception Handling, Input Validation

---

## Folder Structure

```
Bank-Management-System/
│── bank.py         # Bank class - handles all account logic and storage
│── main.py         # Menu-driven entry point
│── data.json       # Account data (auto-created/updated)
│── README.md        # Project documentation
│── LICENSE          # MIT License
│── .gitignore       # Files ignored by Git
```

---

## Installation

1. Make sure **Python 3** is installed:
   ```
   python --version
   ```
2. Clone or download this repository.
3. No extra packages are required — the project only uses Python's built-in modules.

---

## How to Run

1. Open a terminal in the project folder:
   ```
   cd Bank-Management-System
   ```
2. Run the program:
   ```
   python main.py
   ```
3. Follow the on-screen menu to manage bank accounts.

> `data.json` is created automatically the first time you run the program if it doesn't already exist.

---

## Sample Workflow

```
==================================
 BANK MANAGEMENT SYSTEM
==================================
1. Create Account
2. Deposit Money
3. Withdraw Money
4. Check Balance
5. Show Account Details
6. Update Account Information
7. Delete Account
8. Total Accounts
9. Exit
==================================
Enter your choice: 1

--- Create Account ---
Enter your name: Ali Raza
Enter your age: 22
Enter your email: ali@example.com
Set a 4-digit PIN: 4521

Account created successfully! Please note down your details:
name: Ali Raza
age: 22
email: ali@example.com
pin: 4521
account_number: 8NKK37
balance: 0

Enter your choice: 2

--- Deposit Money ---
Enter your account number: 8NKK37
Enter your PIN: 4521
Enter amount to deposit: 500
Deposit successful. New balance: 500

Enter your choice: 9

Thank you for using the Bank Management System. Goodbye!
```

---

## Project Highlights

- Clean separation between the `Bank` class (`bank.py`) and the menu interface (`main.py`)
- Every account lookup goes through a single reusable `find_account` method, avoiding repeated code
- Consistent, meaningful error messages for every invalid action
- Data survives program restarts through simple JSON persistence
- Straightforward logic that avoids unnecessary complexity while still feeling structured and professional

---

## Skills Demonstrated

- Python Object-Oriented Programming (classes, instance methods, encapsulated logic)
- JSON File Handling (reading and writing structured data)
- CRUD Operations (Create, Read, Update, Delete)
- Exception Handling (`try-except` for safe user input)
- File Handling (loading and saving data automatically)
- Input Validation (age, PIN format, email format, deposit limits)
- Problem Solving (designing a real-world system using simple, readable code)

---

## Future Improvements

- Add transaction history for each account
- Add fund transfer between two accounts
- Mask PIN input while typing
- Add interest calculation for savings accounts
- Export account statements to a text or CSV file
- Add a simple login system before accessing account operations

---

## Author

Farhan Khizar

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
