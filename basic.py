import os
 # # print(2+3)
# # # print("a"+"b")
# # # print(2*3)
# # # # print("2"+3)
# # print(2*3)
# # print
# print(10/0)
# print(20+18+17+30+85-3)

# def info():
#     print("hello Vidya")


# info()



# def data(name, age):
#      return ("Name:", name, " Age:", age)
# data("vidya", 21)
# print(data("vidya", 21))

# def data(name = "Vidya",age=21):
#      print("Name:", name, " Age:", age)
# # data("vidya", 21)

# data("sam",22)


# def data(car,bike):
#     print("car :-", car)
#     print("bike :-", bike)
    

# data(bike="2 wheeler",car = "4 wheeler")

# def demo():
#     return(2+3)

# print(demo())


# def vidya():
#     print("Hello")

# vidya()

# def greet(name):
#     print("Hello", name)

# greet("Vandana")


# def add(a, b):
    # print(a + b)
    # print(a - b)
    # print (a*b)
# x = add(10, 20)
# x = add(30, 50)


# y="gobal variable value"
# def demo():
#     print(y)
# #     x="Local variable value"
# #     print(x)

# demo()
# # # print(x)


# addition = lambda x,y: x+y
# print(addition(29,1))

# x = open("vidya.py","x")
# x = open("Vidya.py","a")
# # x.write("print('hiiiiiii')")
# x.write("print('This is my first line')")
# x.write("\nprint('This is my secound line')")
# x.write("\nprint('This is my third line')")
# # print(file.readline())
# x =open("vidya.py","r")
# print(x.read())
# # # x.close()
# print(x.readline())
# print(x.readlines())

# os.remove("vidya.py")
# print .os
# print(dir(os))

# # x = open("main.py","x")
# y = open("module.py","w")
# y.write("print('a= a+b')")
# x.write("print(dir(module)")
# # y = open("module 1.py","x")

# def message(name):
#     print("My name is", name)

# message("vidya")
# message("Manu")
# message("Lochan M")

# class Parent:

#     def __init__(self,sir_name,properties):
#         self.name = sir_name
#         self.properties=properties
#     def data(self):
#         print("my sir_name is ", self.name)

# class child(Parent): 
#     pass

# class child2(Parent):
#     pass

# p=Parent("mangalore","home")
# c=child("singh","building")
# c2=child2("samiksha","helicopter")
# c.data()
# print(p.name,p.properties)
# print(c.name,c.properties)
# print(c2.name,c2.properties)

# p=Parent("mangalore","Home")
# x=Parent("mavintope","Banglow")
# print(p)
# print(x)
# print(x.__dict__)
# print(p.name)
# print(p.__dict__)

# class Animal:
#     def sound(self):
#         print("Dog is barking")
# class dog(Animal):
#    def sound(self):
#        print("i love dog sound")
# d=dog()
# d.sound()
    
# class Animal:
#     def sound(self):
#         print("Animal sound")
# class Dog(Animal):
#     def sound(self):
#         # super().sound()
#         print("Black")

# d=Dog()
# d.sound() 
   
# class dad:
#     def land(self):
#         print("Dad's land")
# class son(dad):
#     def bike (self):
#         print("son's bike")
# s=son()
# s.bike()
# s.land()


# class dad:
#     def land(self):
#         print("Dad's land")
# class mom:
#     def jewellery (self):
#         print("mom's jewellery")
# class brother:
#     def car(self):
#         print("brother's car")
# class sister(dad,mom,brother):
#     def cash(self):
#         print("My cash")

# s=sister()
# s.land()
# s.jewellery()
# s.car()
# s.cash()


# class gfather:
#     def land(self):
#         print("grand father's land")
# class father(gfather):
#     def home(self):
#         print("father's home")
# class son(father):
#     def car(self):
#         print("son's car")

# s=son()
# s.land()
# s.home()
# s.car()

class dad:
    def land(self):
        print("dad's land")
class son1(dad):
    def home(self):
        print("son'1 home")
class son2(dad):
    def car(self):
        print("son's2 car ")

s=son2()
s.land()
s.car()
s.son1()
