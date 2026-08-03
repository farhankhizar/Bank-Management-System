"""
=============================================================================
Project Name : Bank Management System
Module       : main.py
Description  : Menu-driven entry point that lets users interact with the
               Bank class to manage their accounts.
Author       : Farhan Khizar
=============================================================================
"""

from bank import Bank


# Menu
def display_menu():
    print("\n==================================")
    print(" BANK MANAGEMENT SYSTEM")
    print("==================================")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Show Account Details")
    print("6. Update Account Information")
    print("7. Delete Account")
    print("8. Total Accounts")
    print("9. Exit")
    print("==================================")


def main():
    bank = Bank()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            bank.create_account()
        elif choice == "2":
            bank.deposit_money()
        elif choice == "3":
            bank.withdraw_money()
        elif choice == "4":
            bank.check_balance()
        elif choice == "5":
            bank.show_details()
        elif choice == "6":
            bank.update_details()
        elif choice == "7":
            bank.delete_account()
        elif choice == "8":
            bank.total_accounts()
        elif choice == "9":
            print("\nThank you for using the Bank Management System. Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()
