#2) Polymorphism:
 # it has 5 concepts:
# 1. duck typing philosophy
# 2. method overloading
# 3. method overriding
# 4. constructor overloading
# 5. operatoe overloading

#1.duck typing philosophy

class Cat:
    def talk(self):
        print("Meow..Meow..")

class Human:
    def talk(self):
        print("hii hello")

class Duck:
    def talk(self):
        print("Quack.. Quack")

class Bird:
    def chirp(self):
        print("kukuku")

class Dog:
    def bark(self):
        print("bow.. bow") 

def call_talk_method(obj):
    if hasattr (obj, "talk"):
        obj.talk()
    elif hasattr (obj, "bark"):
        obj.bark()
    elif hasattr(obj, "chirp"):
        obj.chirp()                  

# lst = [Cat(), Human(), Duck(), Dog()] # AttributeError: Dog has no attribute 'talk'
# for obj in lst:
#     call_talk_method(obj)  # yaha pe method call ho rahi hai talk ki


# lst = [Cat(), Human(), Duck(), Dog(), Bird()]
# for obj in lst:
#     call_talk_method(obj)

# 2. Method overloading:
#python does not support trditional method overloading like in java
# but if u define two methods with the same name in a class, the last one overwrites the previous one
class Calculator:
    def add(self, a, b):
        return a + b
    
    def add(self, a, b, c):  # this replaces the previous one
        return a + b + c
    
# calc = Calculator()
# print(calc.add(1, 2, 3)) # will run
# print(calc.add(1, 2)) #TypeError: missing 1 required positional arguments:'c'

