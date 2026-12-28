class Account:
    def __init__(self):
        self.__balance = 0

    def getBalance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount


acc = Account()
acc.deposit(100)
acc.deposit(-50)  # rejected
print(acc.getBalance())
