"""
=============================================================================
Project Name : Bank Management System
Module       : bank.py
Description  : Contains the Bank class, which handles account creation,
               deposits, withdrawals, updates, deletion, and JSON storage.
Author       : Farhan Khizar
=============================================================================
"""

import json
import random
import string
from pathlib import Path

DATA_FILE = "data.json"
MIN_AGE = 18
PIN_LENGTH = 4
MAX_DEPOSIT = 10000


class Bank:
    """Handles all bank account operations and data storage."""

    def __init__(self):
        # Load data
        self.accounts = self.load_data()

    # Load data
    def load_data(self):
        if not Path(DATA_FILE).exists():
            return []

        try:
            with open(DATA_FILE, "r") as fs:
                return json.load(fs)
        except (json.JSONDecodeError, ValueError):
            print("Warning: data.json was empty or corrupted. Starting with an empty record.")
            return []

    # Save data
    def save_data(self):
        with open(DATA_FILE, "w") as fs:
            json.dump(self.accounts, fs, indent=4)

    # Generate account number
    def generate_account_number(self):
        letters = random.choices(string.ascii_uppercase, k=3)
        digits = random.choices(string.digits, k=3)
        account_id = letters + digits
        random.shuffle(account_id)
        return "".join(account_id)

    # Find account by number and pin
    def find_account(self, account_number, pin):
        for account in self.accounts:
            if account["account_number"] == account_number and account["pin"] == pin:
                return account
        return None

    # Create account
    def create_account(self):
        print("\n--- Create Account ---")

        name = input("Enter your name: ").strip()
        if name == "":
            print("Error: Name cannot be empty.")
            return

        try:
            age = int(input("Enter your age: "))
        except ValueError:
            print("Error: Age must be a number.")
            return

        if age < MIN_AGE:
            print(f"Error: You must be at least {MIN_AGE} years old to open an account.")
            return

        email = input("Enter your email: ").strip()
        if "@" not in email:
            print("Error: Please enter a valid email address.")
            return

        try:
            pin = int(input("Set a 4-digit PIN: "))
        except ValueError:
            print("Error: PIN must be a number.")
            return

        if len(str(pin)) != PIN_LENGTH:
            print(f"Error: PIN must be exactly {PIN_LENGTH} digits.")
            return

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "account_number": self.generate_account_number(),
            "balance": 0,
        }

        self.accounts.append(account)
        self.save_data()

        print("\nAccount created successfully! Please note down your details:")
        for key, value in account.items():
            print(f"{key}: {value}")

    # Deposit
    def deposit_money(self):
        print("\n--- Deposit Money ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        try:
            amount = int(input("Enter amount to deposit: "))
        except ValueError:
            print("Error: Amount must be a number.")
            return

        if amount <= 0 or amount > MAX_DEPOSIT:
            print(f"Error: You can only deposit between 1 and {MAX_DEPOSIT}.")
            return

        account["balance"] += amount
        self.save_data()
        print(f"Deposit successful. New balance: {account['balance']}")

    # Withdraw
    def withdraw_money(self):
        print("\n--- Withdraw Money ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        try:
            amount = int(input("Enter amount to withdraw: "))
        except ValueError:
            print("Error: Amount must be a number.")
            return

        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            return

        if amount > account["balance"]:
            print("Error: Insufficient balance.")
            return

        account["balance"] -= amount
        self.save_data()
        print(f"Withdrawal successful. New balance: {account['balance']}")

    # Check balance
    def check_balance(self):
        print("\n--- Check Balance ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        print(f"Your current balance is: {account['balance']}")

    # Show details
    def show_details(self):
        print("\n--- Account Details ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        for key, value in account.items():
            print(f"{key}: {value}")

    # Update details
    def update_details(self):
        print("\n--- Update Account ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        print("Note: Age, account number, and balance cannot be changed.")
        print("Leave a field blank to keep it unchanged.")

        new_name = input(f"Name [{account['name']}]: ").strip()
        if new_name != "":
            account["name"] = new_name

        new_email = input(f"Email [{account['email']}]: ").strip()
        if new_email != "":
            if "@" not in new_email:
                print("Error: Invalid email format. Email was not changed.")
            else:
                account["email"] = new_email

        new_pin = input("New 4-digit PIN (or press Enter to skip): ").strip()
        if new_pin != "":
            if new_pin.isdigit() and len(new_pin) == PIN_LENGTH:
                account["pin"] = int(new_pin)
            else:
                print(f"Error: PIN must be exactly {PIN_LENGTH} digits. PIN was not changed.")

        self.save_data()
        print("Account details updated successfully.")

    # Delete account
    def delete_account(self):
        print("\n--- Delete Account ---")

        account_number = input("Enter your account number: ").strip()
        pin = self._read_pin()
        if pin is None:
            return

        account = self.find_account(account_number, pin)
        if account is None:
            print("Error: No account found with that account number and PIN.")
            return

        confirm = input("Are you sure you want to delete this account? (y/n): ").strip().lower()
        if confirm != "y":
            print("Account deletion cancelled.")
            return

        self.accounts.remove(account)
        self.save_data()
        print("Account deleted successfully.")

    # Total accounts
    def total_accounts(self):
        print(f"\nTotal Accounts: {len(self.accounts)}")

    # Helper for reading pin safely
    def _read_pin(self):
        try:
            return int(input("Enter your PIN: "))
        except ValueError:
            print("Error: PIN must be a number.")
            return None
