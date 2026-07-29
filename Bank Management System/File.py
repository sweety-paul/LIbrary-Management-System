import os
from Accounts import Account

def load_file(bank):
    path = os.path.join(os.path.dirname(__file__),"Accounts_detail.txt")
    try:
        with open(path,"r") as f:
            for line in f:
                line = line.strip()
                account_number,name,balance,pin = line.split(":")
                account_number = int(account_number)
                balance = int(balance)
                pin = int(pin)
                account = Account(account_number,name,balance,pin)
                bank.add_account(account)    #---bank.accounts.append(account)  (instead of)
    except FileNotFoundError:
        print("file not found...")

def save_file(bank):
    path = os.path.join(os.path.dirname(__file__),"Accounts_detail.txt")
    with open(path,"w")as f:
        for accs in bank.accounts:
            f.write(f"{accs.account_number}:{accs.name}:{accs.get_balance()}:{accs.get_pin()}\n")
    print("File saved successfully...")