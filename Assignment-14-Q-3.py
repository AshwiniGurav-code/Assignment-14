#Write a lambda function which accepts two numbers and retuens maximum no.

CheckEven = lambda No1, No2: (No1>No2)               #Lambda Function

No1 = int(input("Enter First Number :"))
No2 = int(input("Enter Second Number :"))

result = CheckEven(No1,No2)

if result == True:
    print(f"The Maximum number is First :{No1}")

else:
    print(f"The Maximum Number is Second :{No2}")


       
#OUTPUT:
#C:\Users\Win-10\Desktop\Python\PythonApplications\Assignment-14>python Assignment-14-Q-3.py
#Enter First Number :45
#Enter Second Number :23
#The Maximum number is First :45

