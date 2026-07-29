class ATM:
    def __init__(self,bank):
        self.bank = bank

    def login(self):
        try:
            account_number = int(input("Enter account number: "))
        except ValueError:
            print("Invalid...")
            return
        account = self.bank.search_account(account_number)

        if account is None:
            print("Account not found...")

        else:
            if account.verify_pin():
                return account
            return None

    def menu(self,account):
        while True:
            print("====== ATM MENU ======")

            print("1. Show detail")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transfer")
            print("5. Change PIN")
            print("6. Transaction History")
            print("7. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid...")
                continue

            if choice == 1:
                account.show_detail()

            elif choice == 2:
                try:
                    amount = int(input("Enter deposit amount: "))
                except ValueError:
                    print("Please enter amount...")
                    continue
                account.deposit(amount)

            elif choice == 3:
                try:
                    amount = int(input("Enter withdrawal amount: "))
                except ValueError:
                    print("Please enter amount...")
                    continue
                account.withdrawal(amount)

            elif choice == 4:
                try:
                    receiver_account_number = int(input("Enter reveriver account number:"))
                except ValueError:
                    print("Incorrect...")
                    continue
                
                receiver = self.bank.search_account(receiver_account_number)

                if receiver is None:
                    print("Account not found...")
                else:
                    try:
                        amount = int(input("Enter transfer amount: "))
                    except ValueError:
                        print("Invalid...")
                        continue 
                    account.transfer_money(amount,receiver)

            elif choice == 5:
                account.change_pin()

            elif choice == 6:
                account.show_history()

            elif choice == 7:
                break

            else:
                print("Invalid Option...")

    def start(self):
        account = self.login()

        if account:
            self.menu(account)