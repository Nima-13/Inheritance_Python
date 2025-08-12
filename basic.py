"""print("hello")
print("welcome")
a = 10
b = 10
print(a is b)       # True because both are the same object
print(a is not b)   # False because both are the same object

# a = int(input("Enter a number: "))
# if a % 2==0:
#     print("Even")
# else:
#     print("Odd")"""

# a=100
# b=30
# if a>b:
#     print("true")
# else:
#     print("false")

# a = int(input("enter a num:"))
# if a%2==0:
#     print("even")
# else:
#     print("odd")
# num = int(input("enter a num:"))
# if num<20 and num<30:
#     print("The num is greater between the 20 and 30")
# elif num>30 and num<40:
#     print("The num is greater 30 between the 30 and 40")
# else:
#     print("It is the greatest num")

"""a = 10
print(type (a))
b = "hello"
print(type(b))

for i in range(1,6):
    print(i)

basket = ["apple", "banana", "mango"]
for fruit in basket:
    print(fruit)"""

# # append()
# list=[1,2,3,"Apple","orange"]
# list.append(4)
# print(list)
# # insert
# list.insert(2,"banana")
# print(list)
# list[4]="DOG"
# print(list)
# list.pop()
# print(list)
# list.remove("orange")
# print(list)
# my_list=["orange","apple","blue,"]
# my_list.sort()
# print(my_list)
# List=["hello  welcome  to  python world"]
# joined = " ".join(List) 
# print(List)
# reverse=[4,6,9,1,3]
# reverse.reverse()
# print(reverse)

'''
myList = [1, 2, 2, 3,2,2]
myList.count(2) 
print(myList)

myList.index(2)
print(myList)'''


# tuple=(3.4,3,4,"apple")
# print(type(tuple))


# my_dict = {'name': 'John', 'age': 25}
# print(my_dict.get('age'))            # Output: 25
# print(my_dict.get('address', 'Unknown'))  # Output: Unknown

#GREATEST THREE NUM

# a=int(input("Enter the first number:"))
# b=int(input("Enter the second number:"))
# c=int(input("Enter the third number:"))
# if a>=b and a>=c:
#     print("first")
# elif b>a and b>c:
#     print("second")
# else: 
#     print("third")

#prt num frm 1 to N
# a= int(input("Enter the num:"))
# for i in range (1,a+1):
#     print(i)

#factorial num

# num = int(input("Enter a number: "))
# fact=1

# for i in range(1, num + 1):
#     fact = fact * i

# print("Factorial of", num, "is", fact)

# num = input("Enter a number: ")
# sum = 0

# for digit in num:
#     sum += int(digit)

# print("Sum of digits is:", sum)


# set
# set={1,2,3,4}
# # for i in set:
# print(set)

# set.add(5)
# print(set)
# set_1={6,7,8,9,9}
# set.update(set_1)
# print(set)
# print(1 in set)
# set.remove(1)
# print(set)
# # set.clear()
# # print(set)
# list=[11,12,13]
# set.update(list)
# print(set)
'''def add(n):
    if n == 0:
        print("Goo!")
    else:
        print(n)
        add(n + 1)

add(0)'''
'''def sum_n(n):
    if n == 0:
        return 0
    else:
        return n + sum_n(n - 1) # 3+(3-1)+2(2-1)+1(1-1)+0

print(sum_n(3))  '''

# def call(n):
#    if n==0:
#       print("the value")
#    else:
#        print(n)
#        print( n+1)
# call(2)
       
square = lambda x: x * x
print(square(4))

add=lambda a,b:a+b
print(add(2,1))

num=[1,2]
double=list(map(lambda a:a+a,num))
print(double)

num=[2,3,4,5,7,8]
done=list(filter(lambda  a:a %2 ==0,num))
print(done)
# from functools import reduce
# num=[1,2,3,4]
# product = reduce(lambda x, y: x * y, num)
# print(product)

# class Car:
#   def __init__(self,name,model):
#     self.name=name
#     self.model=model
#   def display(self):
#         print(f"car name is {self.name} and model is {self.model}")
# c=Car("TATA","NEXON")
# c.display()

'''
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show(self):
        print(f"Student Name: {self.name}")
        print(f"Grade: {self.grade}")



s1 = Student("Asha", "A+")
s2 = Student("Rahul", "B")


s1.show()
print("-----")
s2.show()
'''
# class is a blue print of object 
#object is a instances of that class


# class Car:
#  def __init__(self,brand,color):
#     self.brand=brand
#     self.color=color
#  def show(self):
#     print(f"Car name: {self.brand}, Model: {self.color}")
# car1=Car("BMW","WHTE")
# car1.show()


# class Student:
#   def __init__(self,studentname,marks):
#     self.studentname=studentname
#     self.marks=marks
#   def s(self):
#     print(f"My name is {self.studentname}  and my marks is {self.marks}")
# s1=Student("reena",90)
# s1.s()  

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

        





    
