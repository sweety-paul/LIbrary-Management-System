from ATM import ATM
from Banks import Bank
from Bank_System import Bank_system
from File import load_file

bank = Bank()

load_file(bank)

atm = ATM(bank)

system = Bank_system(bank, atm)

system.bank_management_system()