#Data types:
#mutable-- list, set, dictionary, bytearray.
#immutable-- string, integer, float, frozenset, tuple, range, byte, boolean, none, complex no.
#idenfier rules-
#1)cannot use keyword and special charaters
#2)can have digits, alphabets and underscore
#3)cannot start with digits
#4)case sensitive.

# for i in range(0, 11, 2):
#     print(i)
# for i in range(1, 6):
#     print("* " * i)


#control flow--
# conditional statement-- if, elif, else
#transfer statement--break, continue, pass
#iterable statement-- for while



# FUNCTION

# def func():  #memory location
#     return "Hello"

# print(func)

# def func(): #Hello
#     return "Hello"

# print(func()) 

# def func():  #None
#     pass

# print(func())

# def func():  #Memory loc
#     return "Hello"

# res = func
# print(res)

# def func():  #Hello
#     return "Hello"

# res = func
# print(res())

# Function--we have arguments
#1. positional
#2. default
#3. keyword
#4. variable length
#5. variable length keyword

# positional 
# def func(a, b, c):
#     print("inside function")
#     print(a, b, c)

# func (10, 20, 30)

#default
# def func(a, b, c = 30):  #(a, b = 20, c)--noo
#     print("inside function")
#     print(a, b, c)
    
# func (10, 20, 300)

#keyword
# def func(a, b, c):
#      print(a, b, c)
    
# func(c =10,a =20,b =30)

#positional, default and keyword arg

# def func(a, b, c, d, e = 100):
#     print(a, b, c, d, e)

# func(300, c = 20, b = 30, d = 40)  

#variable length args
# def func(a, b, c, d):
#     print(sum([a, b, c, d]))

# func(12, 20, 35, 44)

# def func(*args):
#     print(args)
#     print(sum(args))

# func(1, 2, 3, 4, 5, 6)

# def func(a, b, c, d = 100, *args):
#     print("positional:- ", a, b, c, d)
#     print(args)
#     print(sum(args))

# func(10, 20, 30)

#variable length keyword argument
#args-- tuple. kwargs-- dictionary
# def func(*args, **kwargs):
#     print("args", args)
#     print("kwargs", kwargs)

# func(1, 2, 3, a = 10, b = 20, c = 30)

#nested function:
# def func1():  #memory loc
#     print("inside func1")

# res = func1
# print(res)

# def func1():  #inside func1 none pan yete
#     print("inside func1")
#     return

# res = func1()  #res = func1  # both the methods are same
# print(res)     #print(res())

#nested
# def func1():
#     print("inside func1")
#     def func2():
#         print("inside func2")
#     func2() #func2 is called inside func1 only

# func1()
########same same but little different#####
# def func1():
#     print("inside func1")
#     def func2():
#         print("inside func2")
#     return func2

# res = func1()    # or res = func1()()
# # res()

#closure-- we return something inside the function
# def func1():
#     print("inside func1")
#     def func2():
#         print("inside func2")
#         return "abcd"
#     return func2()

# res = func1()
# print(res)

# VARIABLES-- local, global, non-local
#global -- use anywhere, defined outside any function

# x = "awesome"  # Global variable

# def myfunc():
#     print("Python is " + x)

# myfunc()
# print("Outside world is ", x)

#local variable-- are declared inside function
#and accessible inside funciton only

# def greet():
#     msg = "Hello!"
#     print("Inside function:", msg)

# greet()
# print("Outside function:", msg)  # ❌ NameError!

# def func():
#     z = "zepto"
#     print(z)
# func()
# print(z)# error

# z = "zebra"
# def func():
#     z = "zepto"
#     print(z)

# func()
# print(z)

#can we do global variable inside the function-- yes

# z = "zebra"

# def func():
#     global z
#     z = "zepto"
#     print(z)

# func()
# print(z)


#LAMBDA FUNCTION
#anonymous func
#one liner
#used immediately, not reused

# square = lambda x: x ** 2
# print(square(25))  # Output: 625

# check = lambda x: "Even" if x % 2 == 0 else "Odd"
# print(check(6))  # Output: Even
# print(check(57))  # Output: Odd

#we sort lst of all the tuple
# pairs = [(1,3), (2,5), (3,7), (9, 7), (5,7)]
# sorted_paires = sorted (pairs, key = lambda x: x[1])
# print(sorted_paires)

#higher order function-- filter, map, reduce
# filter--
# lst = [12, 24, 36, 74, 57, 87, 88]

# res = filter(lambda x : x%2 == 0, lst)
# print(list(res))


#map-- will act on each and every element
# lst = [12, 24, 36, 74, 57, 87, 88]

# res = map(lambda x : x%2 == 0, lst)
# print(list(res))

# print(1 == 1 == 1 == 1) #true

# def greet (name, message):
#     print("Hello", name)
#     print(message)

# greet("Jack", "What's going on?")
# greet(message = "Howdy?", name = "Jill")

#how to access dict: 
# d = {"a": "apple"}
# d["a"]  or d.get("a")


# task from 12/09/2025
#a person has address and dob

class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"\n{self.__dict__}"
    
    def __repr__(self):
        return str(self)
    
class Address(Person):
    def __init__(self,name, house, area, city, pin, state):
        super().__init__(name)
        self.housename = house
        self.area = area
        self.city = city
        self.pin_code = pin
        self.state = state


class DOB(Person):
    def __init__(self, date, mth, yr, time):
        self.date_ob = date
        self.month_ob = mth
        self.year_ob = yr
        self.time_ob = time


a1 = Address("Niku", "a nivas", "vidya nagar", "Dharmabad", 400987, "MH")
d1 = DOB(23, "Sept", 2000, "10am") # i didnot use name twice, which i did in next ex

# print(a1)
# print(d1)




class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"\n{self.__dict__}"
    
    def __repr__(self):
        return str(self)

class Address(Person):
    def __init__(self, name, house, area, city, pin, state):
        super().__init__(name)
        self.housename = house
        self.area = area
        self.city = city
        self.pin_code = pin
        self.state = state

class DOB(Person):
    def __init__(self, name, date, mth, yr, time):
        super().__init__(name)
        self.date_ob = date
        self.month_ob = mth
        self.year_ob = yr
        self.time_ob = time

a1 = Address("Pallavi", "a nivas", "vidya nagar", "Dharmabad", 400987, "MH")
d1 = DOB("Pallavi", 23, "Sept", 2000, "10am")

# print(a1)
# print(d1)

# i got to know a new thing via copiolet, that we can use str in two individual class- 
#  -and write a clean code. i wrote it in inheritance.py wala file



