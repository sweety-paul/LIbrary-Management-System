import datetime

class Account:
    def __init__(self,account_number,name,balance,pin):
        self.account_number = account_number
        self.name = name
        self.__balance = balance
        self.__pin = pin
        self.history = []

    def get_balance(self):
        return self.__balance

    def get_pin(self):
        return self.__pin
    
    def show_detail(self):
        print("Account number:",self.account_number)
        print("Name:",self.name)
        print("Balance:",self.__balance)

    def verify_pin(self):
        attempt = 3
        while attempt > 0 :
            try:
                user_pin = int(input("Enter pin: "))
            except ValueError:
                attempt -= 1
                print("Incorrect ...","Attempt left:",attempt)
                continue
            if user_pin == self.__pin:
                print("Access Granted...")
                return True
            else:
                attempt -= 1
                print("Incorrect pin...","Attempt left:",attempt)
        return False

    def deposit(self,amount):
        if amount <= 0 :
            print("please enter positive amount")
        else:
            self.__balance += amount
            stamp = datetime.datetime.now().strftime("%Y-%m-%d,%H:%M")
            self.history.append(f"Debited:${amount}:{stamp}")
            self.print_Receipt("Deposit",amount,stamp)
            print( amount, "debited to your account successfully...")

    def withdrawal(self,amount):
        if amount <= 0 :
            print("Please enter positive amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            stamp = datetime.datetime.now().strftime("%Y-%m-%d,%H:%M")
            self.history.append(f"credited:${amount}:{stamp}")
            self.print_Receipt("Credited",amount,stamp)
            print(amount,"credited from your account successfully...")

    def change_pin(self):
        if not self.verify_pin():
            print("Access denied..")
            return
        try:
            new_pin = int(input("Enter new pin: "))
        except ValueError:
            print("Please enter number...")
            return
        if len(str(new_pin)) == 4:
            print("Pin changed successfully..")
            self.__pin = new_pin
        else:
            print("Please enter 4 - digit pin")
            return new_pin

    def transfer_money(self,amount,other_account):
        if amount <= 0 :
            print("Please enter positive number")
        elif amount > self.__balance:
            print("Insufficient balnance...")
        else:
            self.__balance -= amount
            other_account.__balance += amount
            stamp = datetime.datetime.now().strftime("%Y-%m-%d,%H:%M")
            self.history.append(f"Transfer{amount} to {other_account.name}:{stamp}")
            other_account.history.append(f"Received {amount} from {self.name}:{stamp}")
            self.print_Receipt("Transfer",amount,stamp,other_account.name)
            print("Money transfer to",other_account.name)

    def show_history(self):
        if not self.history:
            print("No transaction yet...")
        else:
            print("TRANSACTION HISTORY")
            for details in self.history:
                print(details)

    def print_Receipt(self,transaction_type,amount,stamp,receiver_name=None):
        print("========== ATM RECEIPT ==========")
        print("Transaction :",transaction_type)
        print("Account No  :",self.account_number)
        print("Name        :",self.name)
        print("Amount      :",amount)
        print("Balance     :",self.get_balance())

        if receiver_name:
            print("Transfer to :",receiver_name)

        print("Date and Time:",stamp)
        print("=" * 35)
        print("Thank you for banking with us!")
        print("=" * 35)