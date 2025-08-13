# inheriting the parent class to the child class

class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return f'{self.name} barks'
d = Dog("Buddy")
print(d.speak())


class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f'Name:{self.name},Age{self.age}')
class Student(Person):
    def __init__ (self,name, age,student_id):
      super().__init__(name,age)
      self.student_id=student_id
    def display(self):
          super().display()
          print(f"student_id:{self.student_id}")
student=Student("Beena",30,"221it030")
student.display()



# 5 types => 1.single 2.mutiple 3.multilevel 4.Hierarchical 5.hybrid

#  1. single  one parebt one child

class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return f"{self.name} sayy hyy"
dog=Dog("Buddy")
print(dog.speak())

# multiple more than one parent class one child class

class Animal:
    def __init__(self,name):
        self.name=name
class Canine:
    def speaks(self):
        return"wolf"

class Dog(Animal,Canine):
    def display(self):
        return f"{self.name} says {self.speaks()}"
dog=Dog("Buddy")
print(dog.display())

# multilevel like block chain  grandparents , parent , child

class College:
    def __init__(self,name):
        self.name=name
    def learn(self):
        return "best college"
class Staff(College):
    def teaching(self):
        return f"{self.name} teacher"
class Student(Staff):
    def student(self):
        return f"{self.name} studing student"
    
s = Student("sachu")
print(s.student())
print(s.teaching())
print(s.learn())


# Hierarchical is a one parent more child 

class Animal:
    def __init__(self,name):
        self.name=name
class Dog(Animal):        
    def speaks(self):
        return f"{self.name} sayss woof"
class Cat(Animal):
    def sound(self):
        return f"{self.name} says meow"
d = Dog("sachu")
c = Cat("nancy")
print(d.speaks())
print(c.sound())

# hybrid mixing of multilevel and multiple

class Animal:
    def __init__(self,name):
        self.name=name

class Canine(Animal):
    def bark(self):
        return "woof"
class Feline(Animal):
    def meow(self):
        return "meow"
class Dog(Canine):
    def speak(self):
     return f"{self.name} say {self.bark()}"
class Cat(Feline):
    def speak(self):
        return f"{self.name} say {self.meow()}"
d=Dog("buddy")
c=Cat("nanacy")
print(d.speak())
print(c.speak())