from Accounts import Account
from File import save_file

class Bank_system:
    def __init__(self,bank,atm):
        self.bank = bank
        self.atm = atm

    def bank_management_system(self):
        while True:
            print("====== BANK MANAGEMENT SYSTEM ======")

            print("1. Create Account")
            print("2. Search Account")
            print("3. Open ATM")
            print("4. Show All Accounts")
            print("5. Save Data")
            print("6. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid...")
                continue

            if choice == 1:
                print("---:Create Account:---")
                try:
                    account_number = int(input("Enter Account number: "))
                    name = input("Enter Name: ")
                    deposite_amount = int(input("Enter Deposit amount: "))
                    pin = int(input("Create pin: "))

                except ValueError:
                    print("Invalid...")
                    continue

                if self.bank.search_account(account_number):
                    print("Account already exists...")
                    continue

                elif deposite_amount < 100:
                    print("First deposited amount should be >= 100")
                    continue

                elif len(str(pin)) != 4:
                    print("please enter 4 digit pin")
                    continue

                else:
                    account = Account(account_number,name,deposite_amount,pin)
                    self.bank.add_account(account)
                    print("Account successfully created...")

            elif choice == 2:
                try:
                    account_number = int(input("Enter Account Number: "))
                except ValueError:
                    print("Invalid...")
                    continue

                found = self.bank.search_account(account_number)

                if found:
                    found.show_detail()
                else:
                    print("Account not found..!")

            elif choice == 3:
                self.atm.start()

            elif choice == 4:
                self.bank.show_accounts()

            elif choice == 5:
                save_file(self.bank)

            elif choice == 6:
                save_file(self.bank)
                break

            else:
                print("Invalid Option...")
                