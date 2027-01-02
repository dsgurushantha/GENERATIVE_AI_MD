# Conditional statements
# if, if else, if elif
# If condition is met then it will proceed to next statements
# else it will come out of that execution

# if condition-> If statement executes a block of code only when
# the condition is True
# 
# Ex 1:
age = int(input("ENter your age "))
# If this condition is satified then only the next print statement
# will print
if age >= 18:
    print("You are eligible to vote") 

# Ex 2:
balance = float(input("Enter your bank balance"))
if balance <= 20000:
    print("you are not eligible to take a loan")


# if-else condition: if condition is satisfied then execute the if block,
# if condition is not satisfied then else block will be executed.
# 
# Ex: 3:
age = int(input("Enter your age"))
if age >= 18:
    print("You are eligible to vote")
else:
    print("you are not eligible for vote") 

# Ex: 4
number = int(input("Enter a number:"))
if number % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")

# if elif -> it is used to check multiple conditions and execute the 
# first match

# Ex: 5
marks = int(input("Enter your marks"))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("The student has been failed in examination")


# Switch statement -> It allows us to execute different block of code 
# based on the conditions, No need to use multiple if elif condition
# blocks, you can use just match case to match the condition

# Ex:
num1 = int(input("Enter your first number: "))
num2 = int(input("Enter yout second number: "))

operator = input("Enter the operator(+, - , *, /): ")

match operator:
    case "+":
        print("Result = ", num1 + num2)
    case "-":
        print("Result = ", num1 - num2)
    case "*":
        print("Result = ", num1 * num2)
    case "/":
        print("Result = ", num1 / num2)
    case "_":
        print("Invalid operator")
    





