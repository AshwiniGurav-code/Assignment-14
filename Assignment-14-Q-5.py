#Write a lambda function which accepts one number and returns True if number is even otherwise False.

CheckEven = lambda No1: (No1 % 2 == 0)              #Lambda Function

No1 = int(input("Please Enter Any Number :"))

print(CheckEven(No1))


#OUTPUT:
#D:\Python\Assignment-14>python Assignment-14-Q-5.py
#Please Enter Any Number :2
#True

#D:\Python\Assignment-14>python Assignment-14-Q-5.py
#Please Enter Any Number :7
#False


