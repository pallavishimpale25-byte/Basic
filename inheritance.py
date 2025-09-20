#OOPS has 4 pillers:
#   Inheritance
#   Abstraction
#   Polymorphism
#   Encapsulation

# 1.Inheritance:
# class a:
#     pass
# class b:
#     pass 
# class c:
#     pass
# obj_c = c()

# it has again 5 classes: single, multi leve, multiple, hierarchical and hybrid
# multilevel---
class A:
    def m1(self):
        print("in A-m1 method")

class B(A):
    def m1(self):
        super().m1()
        print("in B-m1 method")        

class C(B):
    def m1(self):
        super().m1()
        print("in C-m1 method")


# print(C.__mro__)
#MRO--method resolution order(in which direction we see them)
# obj = C()
# obj.m1()

# lst = []
# for i in range(10):
#     if i % 2 == 0:
#         lst.append(i)
# print(lst)       

#with comprehension

# lst = [i for i in range(10) if i%2 == 0]
# print(lst)

#nested func

# def func_1():
#     print("inside func1")
#     def func_2():
#         print("inside func2")
#         def func_3():
#             print("inside func3")
#         func_3()
#     func_2()
# func_1()

# q.9 reverse

# a = "Hello"

# reverse = ""

# for i in a:
#     reverse = i + reverse

# while True:
#     for i in a:
#         reverse = i + reverse
#     break or else

# print(reverse)


# a = [1, 2, 3, 4, 5]

# b = a.copy()
# b[0] = 10

# print(a)
# print(b)

# HAS-A relationship: Address class
class Address:
    def __init__(self, street, city, state, zipcode):
        self.street = street
        self.city = city
        self.state = state
        self.zipcode = zipcode

    def __str__(self):
        return f"{self.street}, {self.city}, {self.state} - {self.zipcode}"

# HAS-A relationship: DOB class
class DOB:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    def __str__(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}" 

# Person class HAS-A Address and HAS-A DOB
class Person:
    def __init__(self, name, address, dob):
        self.name = name
        self.address = address  # Address object
        self.dob = dob          # DOB object

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Date of Birth: {self.dob}")
        print(f"Address: {self.address}")

# Example usage
# address = Address("123 Main St", "Sangamner", "Maharashtra", "422605")
# dob = DOB(15, 9, 1995)
# person = Person("Aarav Deshmukh", address, dob)

# person.display_info()

# multiple parent(inheritance)
class A:
    pass
    # def m1(self):
    #     print("inside A-m1")

class B:
     def m1(self):
        print("inside B-m1")

class C(A, B):  #prefer left side first then right side
    pass
    # def m1(self):    #the op will be inside C-m1
    #    print("inside C-m1")                

# obj = C()
# obj.m1()

# if the parent class has nothing then it will go to object class
# we can know it through mro.(method resolution order)
# agar object mai bhi nahi hai toh AttributeError dega.

class Father:
    def height(self):
        print("height is 5.7")
    def skill(self):
        print("driving")

class Mother:
    def height(self):
        print("height is 5.3")

    def complection(self):
        print("fair")

    def interest(self):
        print("cooking")

class Child(Father, Mother):
    def own_talent(self):
        print("dancing")

# c_obj = Child()
# c_obj.height()
# c_obj.own_talent()
# c_obj.interest() # father ke pass check karega phir mother ke pass

# super keyword parent ka method call karta hai. and super is a temp obj.

class Engine:
    def __init__(self, hp, bs_ser="BS6"):
        self.hoursepower = hp
        self.bs_series = bs_ser
        print("initialized engine")#1

    def start(self):
        print("Engine start...!vroom vroom")    

class Wheels:
    def __init__(self, wc):
        self.wheel_count = wc
        print("initialize wheels")#2


    def rotate(self):
        print("Wheels are rotating..garr garr")

class Car(Engine, Wheels):
    def __init__(self, horspwr, whl_count, brand_name, price):
        super().__init__(horspwr)# first preference engine
        # Engine.__init__(self,horspwr) #we can use both super or engine
        Wheels.__init__(self, whl_count) # explicitely call wheel's init
        self.brand = brand_name
        self.ex_showroom_price = price
        print("initializing car")#3

    def drive(self):
        self.start()
        self.rotate()
        print(f"{self.brand} is driving smoothly")


# obj = Car("1200 cc", 5, "Tata Nexon", "15 lacs" ) #op- just print statement aayenge-1,2,3       
# obj.drive()


# is a relation and has a relation


#hybrid-- write notes about it

