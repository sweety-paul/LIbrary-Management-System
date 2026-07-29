
class Account:
    def __init__(self,name,pin,balance):
        self.name = name
        self.__balance = balance
        self.__pin = pin

    def show_balance(self):
        print(self.name,"Balance:",self.__balance)

    def deposit(self,amount):
        if amount <= 0 :
            print("Invalid input")
        else:
            self.__balance += amount
            print(amount,"DEBITED to your account")
    
    def withdrawal(self,amount):
        if amount > self.__balance:
            print("Insufficient balance")  
        elif amount <= 0:
            print("Invalid")
        else:
            self.__balance -= amount
            print(amount,"Credited from your account")

    def verify_pin(self):
        attempt = 3
        while attempt > 0 :
            try:
                user_pin = int(input("Enter pin:"))
            except ValueError:
                attempt -= 1
                print("Invalid...attempt left",attempt)
                continue
            if user_pin == self.__pin:
                print("Access Granted...")
                return True
            else:
                attempt -= 1
                print("Wrong pin...attempt left",attempt)
        return False
            
            
    def transfer(self,other_account,amount):
        if amount > self.__balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Invalid")
        else:
            self.__balance -= amount
            other_account.__balance += amount
            print(self.name," transfer ",amount," to ",other_account.name)

class Bank:
    def __init__(self):
        self.accounts = []
    
    def show_accounts(self):
        for acc in self.accounts:
            acc.show_balance()

    def add_account(self,account):
        self.accounts.append(account)

    def search_account(self,name):
        for acc in self.accounts:
            if name == acc.name:
                return acc
        return None
    
    def load_file(self):
        try:
            with open("nw_file.txt","r") as f:
                for line in f:
                    line = line.strip()
                    name,pin,balance = line.split(":")
                    pin = int(pin)
                    balance = int(balance)
                    acc = Account(name,pin,balance)
                    self.accounts.append(acc)
        except FileNotFoundError:
            print("File not found...")


class ATM:
    def __init__(self,bank):
        self.bank = bank
    
    def login(self):
        name = input("Enter name:")
        acc = self.bank.search_account(name)

        if acc is None:         #i can also write---- if not acc: then print(account not found)
            print("Account not found")
            return

        if acc.verify_pin():
            return acc
        return None

    def menu(self,account):
        while True:
            print("1.Check balance\n2.Deposit Money\n3.Withdrawal Money\n4.Transfer\n5.Exit")

            try:
                choice = int(input("Enter choice:"))
            except ValueError:
                print("Invalid input...")
                continue

            if choice == 1:
                account.show_balance()
            elif choice == 2:
                try:
                    amount = int(input("Enter deposit amount:"))
                except ValueError:
                    print("Invalid")
                    return
                account.deposit(amount)
            elif choice == 3:
                try:
                    amount = int(input("Enter withdrawal amount:"))
                except ValueError:
                    print("Invalid...")
                    return
                account.withdrawal(amount)
            elif choice == 4:
                receiver_name = input("Enter name:")
                receiver = self.bank.search_account(receiver_name)
                if receiver is None:
                    print("Receiver not found...")
                    continue
                try:
                    amount = int(input("Enter amount:"))
                except ValueError:
                    print("Invalid...")
                    return 
                account.transfer(receiver,amount)
            elif choice == 5:
                break

    def start(self):
        account = self.login()
        if account:
            self.menu(account)
bank = Bank()
bank.load_file()
atm1= ATM(bank)
atm1.start()