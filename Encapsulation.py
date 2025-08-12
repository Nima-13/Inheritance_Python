# 

class Bank:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
       if (amount<self.__balance):
            self.__balance-=amount
       else:
           print("insufficient balnace")
 
    def getBalance(self):
        return self.__balance

account = Bank(1000)
print(account.getBalance())
account.deposit(1000)
print(account.getBalance())
account.withdraw(2500)
print(account.getBalance())



class Clock:
    def __init__(self,title,author,price):
        self. title=title
        self.author=author
        self.__price=price

    def discount(self,percentage):
        if 0 < percentage < 100:
            discount_amount=(percentage  / 100) *self.__price
            self.__price -=discount_amount

    def getPrice(self):
        return self.__price

c = Clock("nature","living",500)
c.discount(10)
print(c.getPrice())
