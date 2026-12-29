#Write a lambda function which acceptss one number and returns True if divisible by 5.

CheckEven = lambda No1: (No1 % 5 == 0)              #Lambda Function

No1 = int(input("Please Enter Any Number :"))

print(CheckEven(No1))


#OUTPUT:
#D:\Python\Assignment-14>python Assignment-14-Q-7.py
#Please Enter Any Number :15
#True

#D:\Python\Assignment-14>python Assignment-14-Q-7.py
#Please Enter Any Number :22
#False