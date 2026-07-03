# # # a=input("Enter the user name :")

# # # if(a == "admin"):
# # #     print("Welcome Admin")
# # # else:
# # #     print("Invalid user")    

# # num = 1

# # x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"

# # print(x)

# # a = int(input("Enter the First number"))
# # b = int(input("Enter the secound number"))
# # c = int(input("Enter the third number"))
# # if (a >= b and a >= c):
# #     print(a," is the largest number")
# # elif(b >= a and b >= c):
# #     print(b," is the largest number")
# # else:
# #     print(c, "is largest number")    

# # x = int(input("Enter a  secret number : "))

# # if (x==7):
# #     print("Correct guess")
# # else:
# #     print("Wrong guess")

# # name = input("Enter your name ")
# # match name:
# #   case "Vidya":
# #     print("Bangalore")
# #   case "samiksha":
# #     print("delhi")
# #   case "sandhya":
# #     print("Andra")

# day = 9
# match day:
#   case 1:
#     print("Monday")
#   case 2:
#     print("Tuesday")
#   case 3:
#     print("Wednesday")
#   case 4:
#     print("Thursday")
#   case 5:
#     print("Friday")
#   case 6:
#     print("Saturday")
#   case 7:
#     print("Sunday")
  

# year = int(input("Enter year"))

# if (year%4 ==0):
#     print("Leap year")
# else:
#     print("not a leap year")

# a = int(input("Enter withdrawal amount "))

# if (a <= 5000):
#     print("Withdraw successful ")
#     print("remaining amount is ",5000-a)
# else:
#     print("Insufficient balance ")

# 17. Login System
# Create:
# username = "samiksha"
# password = "1234"
# Check both username and password.

# name = input("Enter the user name :")
# password = input("Enter the password :")

# if (name == "Samiksha"):                
#     if(password ==1234):
#         print("User logged in ")
# print("Incorrect Id or paaword")

# 18. Shopping Discount
# If purchase amount:
# above 5000 → 20% discount
# above 2000 → 10% discount
# else → No discount

# a= int(input("Enter purchase amount"))

# if (a >= 5000):
#     print(" twenty percent discount")
# elif(a>=2000 and a<5000):
#     print(" 10 percent ")
# else:
#     print("no discount")


# 19. Simple Calculator
# Take:
# two numbers
# operator (+, -, *, /)
# Perform operation using if else.


# a=int(input("Enter first number : "))
# b=int(input("Enter secound number : "))
# o=input("Enter the ooperator : ")
# # print("Sum of two numbers:", a+b)
# # print("Sub of two numbers:", a-b)
# # print("Mul of two numbers:", a*b)
# # print("Div of two numbers:", a/b)

# if(o == "+"):
#     print("Sum of two numbers:", a+b)
# elif(o == "-"):
#     print("Sub of two numbers:", a-b)
# elif(o == "*"):
#     print("Mul of two numbers:", a*b)
# elif(o == "/"):
#     print("Div of two numbers:", a/b)
# else:
#     ("Invalid input")


# 20. Check Greatest Among 3 Numbers
# Using nested if.

# 21. Check Number Type
# Check if number is:
# Positive
# Negative
# Zero


# a = int(input("Enter the First number : "))

# if (a > 0):
#     print("Possitive number")
# if (a < 0):
#     print("Negative number")
# if (a == 0):
#     print("Equal to zero")


# 22. Driving License Eligibility
# Check:
# age ≥ 18 → Eligible
# else → Not Eligible

# a = int(input("Enter your age : "))
   
# if (a >=18):
#     print("Eligible to Vote")
# else:
#     print("Not eligible to vote")      
    
# 23. Mobile Password Attempts
# Correct password = "abcd"
# Allow 1 try:
# Correct → Access Granted
# Wrong → Access Denied

# a = input("Enter password : ")

# if(a == "abcd"):
#     print("Access Granted")
# else:
#     print("Access denied")

# a = int(input("Enter the electricity bill units : "))

# if (a <= 100):
#     print("amount payble", a*5)
# else:
#     print("amount payable", a*10 )

# a = int(input("Mention the day number : "))

# if(a == 1):
#     print("Monday")
# elif(a == 2):
#     print("Tuesday")
# elif(a == 3):
#     print("wedensday")
# elif(a == 4):
#     print("Thursday")
# elif(a == 5):
#     print("Friday")
# elif(a == 6):
#     print("Saturday")
# elif(a == 7):
#     print("Sunday")

# 20. Check Greatest Among 3 Numbers
# Using nested if.

# a = int(input("Enter the first number : "))
# b = int(input("Enter the secound number : "))
# c = int(input("Enter the third number : "))

# if (a >= b):
#     if (a >= c):
#         print( a,"is the greatest number")
#     else:
#         print(c,"is the greatest number")
# elif(b >= c):
#     if(b >=a):
#         print(b,"is the greatest number")
#     else:
#         print(a,"is the biggest number")
# else:
#     if(c >= a):
#         if(c >= b):
#             print(c ,"is greater number")
#         else:
#             print(b," is the greater number ")

# name = "Vidya"
# print(word(:-3:-2))

# Removes specific values from the list.
# numbers = [10, 20, 30, 10, 20 ]
# numbers.remove(20,30)
# print(numbers)

# numbers = [10, 20, 30]
# numbers.pop(2)
# # r = numbers.pop()
# print(r)

# numbers = [10, 20, 30]
# # numbers.pop(2)
# # print("Updated List:", numbers)
# removed = numbers.pop(2)

# print("Removed:", removed)
# # print("Updated List:", numbers)

# numbers = [10, 20, 30,40]
# numbers.clear()
# print(numbers)
# numbers.pop()
# print(numbers)

# numbers = [10, 20, 30, 40, 50]
# del numbers
# print(numbers)

# numbers = [40,10, 20, 30,40]
# # del numbers[1]
# # print(numbers)
# # print(numbers.index(40))
# # print(numbers.index(40))
# numbers.sort()
# print(numbers)
# numbers.reverse()
# print(numbers)


# names=["Vidya","Samiksha","Vandana","smitha"]
# a=names
# print(a)
# a.append("new student")
# print(names)

# new_list = names.copy()
# new_list.append("sangeetha")
# print(new_list)


# students = ["Rahul", "Aman", "Priya"]

# for i in students:
#     print(i)

# numbers = [10, 20, 30, 40]
# numbers[1]="Vidya"
# print(numbers)

# numbers = (10, 20, 30, 40)
# numbers[1]="Vidya"
# print(numbers)

# a = ("",)

# print(type(a))

# numbers = (1, 2, 2, 3,5,5,5,)
# print(numbers.count(5))

# a,b,c= ("samiksha", "vidya","sangeetha")
# print(a)
# print(b)
# print(c)

# a = set()
# print(type(a))
# l=[]
# print(type(l))
# t=()
# print(type(t))
# set={}
# print(type(set))

# s= set()
# print(type(s))
# # # print(a.index("vidya"))

# numbers = {10, 20, 30}

# numbers = {1,2,4,5,6,7,8}
# print("after removing random element ")
# print(numbers)

# numbers.pop()
# # x=numbers.pop()
# # print(x)
# print("after removing random element ")
# print(numbers)


# x=numbers.pop()
# print(x)

# Print 1 to 20 using for loop

# for i in range(1,21):
#     print(i)


# for i in range(1,20):
#     if(i%2==0):
#         print(i)

# Skip number 5 using continue

# for i in range (1,10):
#   if(i==5):
#     continue
#   print(i)


# i = ("Vidya","Vandana","Sangeetha","Smitha","Ramya")

# if i ==("Sangeetha"):
#     break
# print(i)

# name = input("Enter user name ")

# while True:
#     name=input("Enter name: ")

#     if name=="exit":
#         break

#     print(name)

# # Stop loop at 7 using break

# for i in range (10):
 
#  if i==7:
#    break
#  print(i)
  
student = { "name": "Vidya",
           "age": 31}
# print(type(student))
# print(student["city"])
# print(student.get("Name"))
student["city"]="Bangalore"
print(student)
student["city"]="Davangere"
print(student)

