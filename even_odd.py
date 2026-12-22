# number=int(input("Enter your number: "))
# if number%2==0:
# print("Your number is even.")
# else:
# print("Your number is odd.")

# def even_odd (number):
#  if number%2==0:
#   print("your number is even")
#  else:
#   print("Your number is odd")
# number=int(input ("Enter your number: "))
# even_odd (number)

# local varaiable pass in function
# def even_odd():
#  number=127
#  if number%2==0:
#   print("your number is even")
#  else:
#     even_odd ()
# print("Your number is odd")


def login_status(username, password):
    if username == "admin" and password == "1234":
        return True
    else:
        return False


status = login_status("admin", "1234")
if status:
    print("Login successful")
else:
    print("Login failed")
# This is a very useful example for your QA students to see how automated checks evaluate boolean return values.
