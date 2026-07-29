
class Bank:
    def __init__(self):
        self.accounts = []

    def search_account(self,account_number):
        for accs in self.accounts:
            if accs.account_number == account_number:
                return accs
        return None

    def add_account(self,account):
        self.accounts.append(account)

    def show_accounts(self):
        if not self.accounts:
            print("No Account Found...")
            return
        for accs in self.accounts:
            accs.show_detail()
            print("-"*35)