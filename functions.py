# A function is a block of code which only runs when it is called.A function can return data as a result.
# A function helps avoiding code repetition.You can call the same function multiple times:
# Types
# 1. built in functions
# 2. User define function
# print("Hello world")
# name=input ("Enter your name: ")
# numbers=[1, 2, 3, 4,5]
# print (type (name))
# print (len (numbers))
# print (max (numbers))
# print (min(numbers))

# User Defined Functions:# In Python, a function is defined using the def keyword, 
# followed by a function name and parentheses:
# Syntax:
# def function_name():
# statements
#Call the function
# function_name ()
# def greet () :
#  print("Hello, Good afternoon")
#  print ("Hello, Good morning")
#  print("Hello, Good evening")
# greet ()
#Function with parameter
# def greet (name):
#  print ("Hello, Good afternoon", name)
#  print ("Hello, Good morning", name)
#  print ("Hello, Good evening", name)
# greet ("Sachin")
# greet ("Ram")
# greet ("Shyam")

# With functions - reusable code:
# def fahrenheit_to_celsius(fahrenheit):
#   return (fahrenheit - 32) * 5 / 9
# print(fahrenheit_to_celsius(77))
# print(fahrenheit_to_celsius(95))
# print(fahrenheit_to_celsius(50))

# def add (number1, number2):
#   result=number1+number2
#   print ("The sum of two numbers is: ", result)
# add (12, 34)
# def diff (number1, number2):
#   result=number1-number2
#   print(result)

# Return Values:
# Functions can send data back to the code that called them using the return statement.

# The return statement is used inside a function to send a result or value back to the place where the function was called.
# In simple words:return = Calculate something and give the result back.
# When a function reaches a return statement, it stops executing and sends the result back:

# Function Without Return
# def add():
#     a = 10
#     b = 20
#     print(a + b)
# add()

# Function With Return
# def add():
#     a = 10
#     b = 20
#     return a + b  #Calculates the sum and sends 30 back.
# result = add()   #Calls the function and stores the returned value in result.
# print(result)

# A parameter is a variable written inside the parentheses of a function definition. It receives a value when the function 
# is called.
# In simple words:
# Parameter = A variable that accepts information from the user or function call.
# def add_numbers(a, b):
#     return a + b
# result = add_numbers(10, 20)
# print("Sum is:", result)

# - name = Parameter (defined in the function).
# - "Vishnu" = Argument (actual value passed to the function).
# - greet("Vishnu") = Function call.
def greet(name):
    print("Hello", name) 
greet("Vishnu")

# A function that returns a value:
# def get_greeting():
#   return "Hello from a function"
# message = get_greeting()
# print(message)
# You can use the returned value directly:
# Example: Using the return value directly:
# def get_greeting():
#   return "Hello from a function"
# print(get_greeting())

# def mul (number1, number2):
#  result=number1*number2
#  return result
# multiplication=mul(2,7)
# print (multiplication+10)

# Example 1 - Login Validation
def validate_login(username, password):
 if username == "admin" and password == "1234":
     return True
 return False
result = validate_login("admin", "1234")
print("Login successful:", result)