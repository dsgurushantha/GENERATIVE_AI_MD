# print is a key world which will help you to print on the screen

print("Hello World")

print("Hi this is Gurushantha")

print("Hi hope you are doing well")

# To Run any python application we need to create an VIRTUAL ENVIRONMENT
# We need to create always virtual environment so our program will run in 
# Virtual environment is a different container both application will run in the same machine but we have 
# created different virtual environment and running our application by installing the different 
# dependencies
# Virtal env A , Virtual env B
# No overlapping between the virtual environments

# commands to create virtual environment
# python3 -m venv .venv
# source .venv/bin/activate

# uv init .
# source .venv/bin/activate

# to run application 
# python 01_Prg.py
# uv run 01_Prg.py

# Input -> It is an inbuilt function it accepts the input from the user
name = input("Enter your name")

# name is an variable -> which will hold some value it will store in it
# by changing the value at one place so it will replicate in all places
# variable hold all types of values

print("Welcome", name)

# Data type : Our data which in format of type we need to define
# python data types
# 1. Integer    -> Al the numbers are integer, ex: 23, 87, 34
# 2. Float      -> Number with decimal format ex: 23.5, 14.3, 16.4
# 3. String     -> The value which are stored in "" or '' double or single quotes ex: "Guru", "Ram"
# 4. Boolean    -> Is having only 2 values, True, False, 0, 1, yes, no


# type function : It will say which type of data type
# type is an inbuilt funtion called type() -> check the data type from python
# Ex:
age = 22
height = 5.9
name = "Python"
student = True

print(type(age))
print(type(height))
print(type(name))
print(type(student))

# Type casting -> Converting one data type into another data type
num1 = input("Enter First Number") 
# 10
num2 = input("Enter second number")
# 20
# here both the numbers are came as string and combined
print(num1 + num2)
# output: 1020

#  if we specify while taking the input itself

num3 = int(input("Enter first number"))
num4 = int(input("Enter second number"))

print(num3+num4)

marks = 95
print(type(marks))
marks = str(marks)
print(type(marks))

# calculate the average marks of student
# Take marks of 3 students as input in the form of float and then findout average

s1=float(input("Enter a s1 marks"))
s2=float(input("Enter a s2 marsk"))
s3=float(input("Enter a s3 marks"))

sum = s1 + s2 + s3

average_of_students = sum / 3

print("Average of Students:", average_of_students)