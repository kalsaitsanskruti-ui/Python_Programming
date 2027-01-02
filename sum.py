# a = (input("enter 1st value"))
# b = int(input("enter 2vlaue"))
# print(a+b)

# class Animal():
#     def sound (self):
#         print("dog is spark")

# class Cat(Animal):
#     def sound(self):
#         print("cat is meow")

# animal=Cat()
# animal.sound()


# 
#Take a number and check whether it is greater than 100, less than 100, or equal to 100.
# num = 67

# if num > 100:
#     print("Greater than 100")
# elif num < 100:
#     print("Less than 100")
# else:
#     print("Equal to 100")

#Take marks and display
#90–100 → Grade A
#75–89 → Grade B
#60–74 → Grade C
#40–59 → Grade D
#Below 40 → Fail

# marks = 87
# if marks>=90:
#     print("grade A")

# elif marks>=80:
#     print("B grade")

# elif marks>=70:
#     print("c grade")


# else:
#     print("fail")


#Take three numbers and find the largest number.

# a = 56
# b = 97
# c = 67

# if a >= b and a >= c:
#     print("largest = a")
# elif b >= a and b >= c:
#     print("largest = b")
# else:
#     print("largest = c")

# #Take three numbers and find the smallest number.
# a = 56
# b = 97
# c = 67

# if a >= b and a >= c:
#     print("smallest = a")
# elif b >= a and b >= c:
#     print(" smallest= b")
# else:
#     print("smallest = c")


#Take a person's age and check:

#Below 13 → Child
#13–19 → Teenager
#20–59 → Adult
#60+ → Senior Citizen

age = 67

# if age<=13:
#     print("childern")
# elif age<=19:
#     print("teenager")
# elif age<=59:
#     print("adult")
# else:
#     print("senior citizen")


# #Take a year and check whether it is a leap year or not.
# year = 2022

# if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#     print("Leap Year")
# else:
#     print("Not a Leap Year")




# #ake a character and check whether it is a vowel or consonant.
# ch = "sandhya"

# if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
#     print("Vowel")
# else:
#     print("Consonant")



# #Take a number and check whether it is divisible by both 3 and 5.
# num = 6

# if num % 3 == 0 and num % 5 == 0:
#     print("The number is divisible ")
# else:
#     print("The number is not divisible ")



# # Take username and password and check whether the login credentials are correct.
# username = "sanskruti"
# password = 12345



# if username == "sanskruti"and password == 12345:
#     print("Login successful")
# else:
#     print("Invalid username or password")




# #Take marks and attendance. Check whether a student is eligible for the exam if:
# marks = 89
# attendance = 78

# if marks >= 40 and attendance >= 75:
#     print("Student is eligible for the exam")
# else:
#     print("Student is not eligible for the exam")


# #Take marks and attendance. Check whether a student is eligible for the exam if:
# marks = 89
# attendance = 78

# if marks >= 40 and attendance >= 75:
#     print("Student is eligible for the exam")
# else:
#     print("Student is not eligible for the exam")



#Create a Simple Calculator.Take two numbers and an operator (+, -, *, /) and perform the operation using if-elif-else.

# a = 10
# b = 5
# op = input("Enter operator (+, -, *, /): ")

# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# elif op == "/":
#     print(a / b)
# else:
#     print("Invalid operator")



#Create a Movie Ticket System.
#Take age and calculate ticket category:
#Below 5 → Free
#5–12 → Child Ticket
#13–59 → Regular Ticket
# #60+ → Senior Citizen Ticket

# age = 45

# if age < 5:
#     print("Free")
# elif age <= 12:
#     print("Child Ticket")
# elif age <= 59:
#     print("Regular Ticket")
# else:
#     print("Senior Citizen Ticket")

#: Create a Shopping Discount System:

#Purchase ≥ ₹5000 → 20% discount
#Purchase ≥ ₹3000 → 15% discount
#Purchase ≥ ₹1000 → 10% discount
#Below ₹1000 → No discount

# purchase = 56789
# if purchase >= 5000:
#     print("20% discount")
# elif purchase >= 3000:
#     print("15% discount")
# elif purchase >= 1000:
#     print("10% discount")
# else:
#     print("No discount")

#Create an Electricity Bill Calculator based on units consumed:

#Up to 100 units → ₹5/unit
#101–200 → ₹7/unit
#Above 200 → ₹10/unit

# units = 567

# if units <= 100:
#     bill = units * 5
#     print("Electricity Bill: ₹", bill)

# elif units <= 200:
#     bill = units * 7
#     print("Electricity Bill: ₹", bill)

# else:
#     bill = units * 10
#     print("Electricity Bill: ₹", bill)

#Take three sides and check whether a triangle is valid or not.
# a = 36
# b = 34
# c = 67

# if a + b > c and a + c > b and b + c > a:
#     print("Valid Triangle")
# else:
#     print("Not a Valid Triangle")



#Equilateral
#Isosceles
#Scalene

# a = 78
# b = 34
# c = 56

# if a == b and b == c:
#     print("Equilateral Triangle")
# elif a == b or b == c or a == c:
#     print("Isosceles Triangle")
# else:
#     print("Scalene Triangle")

#Take a number and check whether it is a 3-digit number, 2-digit number, 1-digit number, or more than 3 digits.
# num = 567

# if num >= 100 and num <= 999:
#     print("3-digit number")
# elif num >= 10 and num <= 99:
#     print("2-digit number")
# elif num >= 0 and num <= 9:
#     print("1-digit number")
# else:
#     print("More than 3 digits")

#Take salary and calculate tax based on salary slabs.
# salary = 100000000

# if salary <= 250000:
#     print("No Tax")
# elif salary <= 500000:
#     print("5% Tax")
# elif salary <= 1000000:
#     print("20% Tax")
# else:
#     print("30% Tax")


# #Create a Student Result System using marks of 5 subjects. Calculate total, percentage, and grade using conditional statements.
# m1 = 67
# m2 = 90
# m3 = 98
# m4 = 78
# m5 = 90

# total = m1 + m2 + m3 + m4 + m5
# percentage = total / 5

# print("Total:", total)
# print("Percentage:", percentage, "%")

# if percentage >= 90:
#     print("Grade A")
# elif percentage >= 75:
#     print("Grade B")
# elif percentage >= 50:
#     print("Grade C")
# else:
#     print("Grade D")

# balance = 1000
# withdraw = 1000

# minimum_balance = 1000

# if withdraw <= 0:
#     print("Invalid withdrawal amount")
# elif withdraw > balance:
#     print("Insufficient balance")
# elif balance - withdraw < minimum_balance:
#     print("Minimum balance condition not satisfied")
# else:
#     balance = balance - withdraw
#     print("Withdrawal successful")
#     print("Remaining balance:", balance)

# month = 11

# months = {
#     1: ("January", 31),
#     2: ("February", 28),
#     3: ("March", 31),
#     4: ("April", 30),
#     5: ("May", 31),
#     6: ("June", 30),
#     7: ("July", 31),
#     8: ("August", 31),
#     9: ("September", 30),
#     10: ("October", 31),
#     11: ("November", 30),
#     12: ("December", 31)
# }

# if month in months:
#     name, days = months[month]
#     print(name, "has", days, "days.")
# else:
#     print("Invalid month number!")


# food = "Pizza"
# quantity = 3

# if food == "Pizza":
#     price = 200
# elif food == "Burger":
#     price = 100
# elif food == "Pasta":
#     price = 150

# total = price * quantity

# if total >= 500:
#     discount = total * 10 / 100
# elif total >= 300:
#     discount = total * 5 / 100
# else:
#     discount = 0

# bill = total - discount

# print("Food:", food)
# print("Quantity:", quantity)
# print("Total:", total)
# print("Discount:", discount)
# print("Final Bill:", bill)



# # Q1 - take the usesr name,age,and city and display the details.
# name = input("enter your name")
# num = int(input("enter your age"))
# city = input("enter your city name")
# print("Enter your name =",name)
# print("Enter your age =",num)
# print("Enter your city name =",city)



# # Q3 - find the area of rectangle using lenght and width.
# len = int(input("enter area of len"))
# width =int(input("enter area of width"))
# print(len*width)
# print("____________________")



# # Q4 - find the area of circle using radius
# pie = float(input("enter area of circle "))
# r =  float(input("enter area of radius"))
# print (pie*r*r)
# print("____________________")


# #  Q5 - find the area and perameter of a square
# side = float(input("enter the side of square"))
# area = side * side 
# parameter = 4*side
# print(area)
# print(parameter)
# print("____________________")


# # Q6 - convert celsius to fahrenheit
# celsius = float(input("enter tempreture in celsius"))
# fahrenheit = (celsius * 9/5)+ 32
# print ("fahrenheit=",fahrenheit)
# print("____________________")



# # Q8 - calculate simple interset
# principal = float(input("Enter Principal Amount"))
# rate = float(input("Enter Rate of Interest"))
# time = float(input("Enter Time in years "))
# si = (principal*rate*time) / 100
# print(si)
# print("____________________")



# # Q9 - find the avrage of 3 numbers
# num1 = int(input("enter your num1"))
# num2 = int(input("enter your num2"))
# num3 = int(input("enter your num3"))
# avg = (num1+num2+num3)/3
# print("total avrage =",avg)
# print("_______________")



# # Q10 - convet senconds into hours,min,and seconds
# total_seconds = int(input("Enter seconds: "))
# hours = total_seconds /3600
# remaining_seconds = total_seconds % 3600
# minutes = remaining_seconds / 60
# seconds = remaining_seconds % 60
# print("Hours:", hours)
# print("Minutes:", minutes)
# print("Seconds:", seconds)
# print("_______________")


# # Q11 - take 5 subject marks and calculate total and percentage
# print("calculate per =")
# num1 = int(input("enter marathi marks"))
# num2 = int(input("enter hindi marks"))
# num3 = int(input("enter english marks"))
# num4 = int(input("enter math marks"))
# num5 = int(input("enter science marks"))
# obtmarks = (num1+num2+num3+num4+num5)
# totalmarks = 500
# percentage = (obtmarks/totalmarks)*100
# print ("enter obtmarks =",obtmarks)
# print ("enter totalmarks =",totalmarks)
# print( "total percentage=",percentage)
# print("______________")


# # Q12 - create an employee salary calculate (baisc ,HRA, DA ,gross salary)
# basic_s = float(input("Enter basic salary"))
# hra = basic_s * 20/100
# da = basic_s * 10/100
# gross_s = basic_s + hra+ da
# print (" basic salary :",basic_s)
# print ("HRA :",hra)
# print ("DA :",da)
# print ("gross salary :",gross_s)
# print("______________")


# # Q13 - create a shopping bill (product name, prize ,quantity) 
# product_n = input("Enter product name")
# prize = float(input("enter product prize"))
# quantity = int(input("enter product quantity"))
# total = prize * quantity
# print ("enter product name =",product_n)
# print ("enter product prize =",prize)
# print ("enter product quantity =",quantity)
# print ("total =",total)


# #Create an Age Calculator using Birth Year.
# current_years = 2026
# birth_years = int (input("Enter your birth year"))
# age = current_years - birth_years
# print("age =",age,"year")


# # create a BMI calculator program in python
# weight = float(input("Enter your weight"))
# height = float(input("Enter your height"))
# BMI = weight /(height**2)
# print("BMI=",BMI)


# #create an electrical bill calculator
# unit = float(input("Enter your unit number"))
# rate = float(input("Enter your per unit rate"))
# bill = unit*rate
# print("electrical Bill=",bill)

# # Movie Ticket Price Calculator
# age = int(input("Enter your age "))
# if age < 12:
#     print("Ticket Price = ₹100")
# elif age < 60:
#     print("Ticket Price = ₹200")
# else:
#     print("Ticket Price = ₹150")


# # Calculate Percentage & Grade
# sub1 = float(input("Enter marks for Subject 1: "))
# sub2 = float(input("Enter marks for Subject 2: "))
# sub3 = float(input("Enter marks for Subject 3: "))
# sub4 = float(input("Enter marks for Subject 4: "))
# sub5 = float(input("Enter marks for Subject 5: "))
# total = sub1 + sub2 + sub3 + sub4 + sub5
# percentage = total / 5

# if percentage >= 90:
#     grade = "A+"
# elif percentage >= 80:
#     grade = "A"
# elif percentage >= 70:
#     grade = "B"
# elif percentage >= 60:
#     grade = "C"
# elif percentage >= 50:
#     grade = "D"
# else:
#     grade = "F"
# print("Total Marks:", total)
# print("Percentage:", percentage, "%")
# print("Grade:", grade)



# INR to USD Currency Converter
exchange_rate = 87.0

inr = float(input("Enter amount in INR: "))
usd = inr / exchange_rate

print("INR:", inr)
print("USD:", round(usd, 2))



# #create a login system (username &password )
# username = input("Enter Username: ")
# password = input("Enter Password: ")

# print(username )
# print(password)




# # Simple EMI Calculator
# P = float(input("Enter Loan Amount: "))
# R = float(input("Enter Annual Interest Rate (%): "))
# T = int(input("Enter Loan Tenure (Years): "))

# r = R / (12 * 100)     
# n = T * 12             
# EMI = (P * r * (1 + r) ** n) / ((1 + r) ** n - 1)
# print("Monthly EMI =", EMI)



# #create a student addmision
# name = input("Enter Student Name: ")
# age = input("Enter Age: ")
# gender = input("Enter Gender: ")
# course = input("Enter Course: ")
# mobile = input("Enter Mobile Number: ")
# print("Name:", name)
# print("Age:", age)
# print("Gender:", gender)
# print("Course:", course)
# print("Mobile:", mobile)

# print("Admission Form Submitted Successfully")


# # Restaurant Billing System
# item1 = input("Enter Item 1: ")
# price1 = float(input("Enter Price 1: "))

# item2 = input("Enter Item 2: ")
# price2 = float(input("Enter Price 2: "))


# total = price1 + price2 
# gst = total * 0.05     
# bill = total + gst
# print(item1, ":", price1)
# print(item2, ":", price2)
# print("Total Amount :", total)
# print("GST (5%)     :", gst)
# print("Final Bill   :", bill)

# #create an emplployee salary slip generator
# name = input("Enter Employee Name: ")
# salary = int(input("Enter Salary: "))
# print("Name:", name)
# print("Salary:", salary)

# print("Slip Generated Successfully")