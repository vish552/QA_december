# if	Checks the first condition.
# elif	Checks another condition if the previous one is false.
# else	Executes when all previous conditions are false.

# Question1: Ask the user for a number and determine whether it is positive, negative, or zero.

# number = float(input("Enter a number: "))
# if number > 0:
#     print("The number is Positive")
# elif number < 0:
#     print("The number is Negative")
# else:
#     print("The number is Zero")

# Question2: Ask the user for their age and classify them into the following categories:
# Age Classification 0–12 Child, 13–19 Teenager,20–59 Adult,60+ Senior
# LOGICAL OPERATOR and
# The and operator means BOTH conditions must be TRUE.

# age=int(input("Enter your age: "))
# if age >=0 and age <=12:
#  print("You are a Child")
# elif age >= 13 and age <= 19:
#     print("You are a Teenager")
# elif age >= 20 and age <= 59:
#     print("You are an Adult")
# elif age >= 60:
#     print("You are a Senior")
# else:
#     print("Invalid Age")

# Question3: Ask the user for marks and print the corresponding grade.
# Marks	    Grade
# 90–100	A+
# 80–89	    A
# 70–79 	B
# 60–69 	C
# Below 60	Fail
# marks=float(input("Enter your marks: "))
# if marks >=90 and marks <=100:
#     print("You achieved Grade A+")
# elif marks >=80 and marks <=89: # elif marks >=80 and marks <90:
#     print("You achieved Grade A")
# elif marks >=70 and marks <=79:
#     print("You achieved Grade B")
# elif marks >=60 and marks <=69:
#     print("You achieved Grade C")
# elif marks >= 0 and marks < 60:
#     print("You Failed")
# else:
#     print("Invalid Marks")
