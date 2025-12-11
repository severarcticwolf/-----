class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
        self.__number = 192525

    def get_accNumber (self):
        return self.__number

    def deposit(self, amount):
        if amount>0:
            self.__balance += amount
        else:
            print("Сумма должна быть положительной")

    def withdraw(self, amount):
        if amount <=0:
            print("Сумма должна быть положительной")
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Сумма на счету меньше нуля")

    def get_balance(self):
        return self.__balance
    
account = BankAccount(1000)
account.deposit(754)
account.withdraw(250)
balance = account.get_balance()
print(account.get_accNumber())
print(account.get_balance())

