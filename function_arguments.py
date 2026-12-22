# A PARAMETER is the variable listed inside the parentheses in the function definition.
# An ARGUMENT is the actual value that is sent to the function when it is called.

# def my_function(name): # name is a parameter
#   print("Hello", name)
# my_function("Emil") # "Emil" is an argument
#ARGUMENTS
# def intro(name, age):
#  print("Name:", name)
#  print("Age:", age)
# intro("Sachin",23)

# def my_function(fname):
#   print(fname + " Refsnes")
# my_function("Emil")
# my_function("Tobias")
# my_function("Linus")

# ***** KEYWORD ARGUMENTS *********
# You can send arguments with the key = value syntax
# def my_function(animal, name):
#   print("I have a", animal)
#   print("My", animal + "'s name is", name)
# my_function(animal = "dog", name = "Buddy")

# ***** POSITIONAL ARGUMENTS ********
# When you call a function with arguments without using keywords, they are called positional arguments.
# Positional arguments must be in the correct order:
# Example
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)
my_function("dog", "Buddy")

# ARGUMENTS:
# Information can be passed into functions as arguments.
# Arguments are specified after the function name, inside the parentheses. You can add as many arguments as you want,
# just separate them with a comma.The following example has a function with one argument (fname). When the function is called,
#  we pass along a first name, which is used inside the function to print the full name:

# def my_function(fname):
#   print(fname + " Refsnes")
# my_function("Emil")
# my_function("Tobias")
# my_function("Linus")