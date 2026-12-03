class BankAccount:
    def __init__(self, pinnumber):
        self.__pinnumber = pinnumber
        self.__balance = 100.00
    def deposit(self, pinnumber, amount):
        if pinnumber == self.__pinnumber:
            self.__balance += amount
            return self.__balance
    def withdraw(self, pinnumber, amount):
        if pinnumber == self.__pinnumber:
            if amount <= self.__balance:
                self.__balance -= amount
                return self.__balance
    def change_pin(self, pinnumber, new_pin):
        if pinnumber == self.__pinnumber:
            self.__pinnumber = new_pin
    def  get_balance(self, pinnumber):
        if pinnumber == self.__pinnumber:
            return self.__balance
        

acccount = BankAccount("dale")
print(acccount.get_balance("dale"))