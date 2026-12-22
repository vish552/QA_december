#Loops
# for loop syntax: A for loop is used for iterating over a sequence 
# (that is either a list, a tuple, a dictionary, a set, or a string).
# for variable in range/sequence:
#  statement

# for i in range(5):
#  print("hello world")
# for i in range(10):
#   print(i)
# for i in range(1, 11):
#   print(i)
# for i in range(1, 11, 2):  # 1 3 5 7 9
#   print(i)
# Table: 45 x 1 = 45,45 x 2= 90........
# number=int (input("Enter your number: "))
# for i in range (1,11):
#  print (number, "x", i, "=", number*i)

# With the for loop we can execute a set of statements, once for each item in a list, tuple, set etc.
# Print each fruit in a fruit list:
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   print(x)

# With the break statement we can stop the loop before it has looped through all the items:
# Exit the loop when x is "banana":

# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   print(x)
#   if x == "banana":
#     break

# Exit the loop when x is "banana", but this time the break comes before the print:
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#   if x == "banana":
#     break
#   print(x)

# WHILE LOOP: With the while loop we can execute a set of statements as long as a condition is true.
# SYNTAX:
# while condition:
# statement
# i=1
# while i<=10:
#  print(i)
#  i=i+1     #control statement {Note: remember to increment i, or else the loop will continue forever.}

#  BREAK, CONTINUE AND PASS STATEMENT
# for i in range(12):
#     if i == 5:
#         break
#     print(i)
#     print("\n")

# for i in range(12):
#     if i == 5:
#         continue #1 2 3 4 6 7 8 9 10 11 continue Skips the current iteration.Continues with the next iteration.
        # Used to skip particular values.
        # 
# print(i)
# print("\n")
# for i in range(12):
#     if i == 5:
#         pass
#     print( i)

def print_numbers():
 for i in range (11):
  print(i)
print_numbers()