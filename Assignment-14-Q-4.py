#Write a lambda function which accepts two numbers and retuens minimum number.

CheckEven = lambda No1, No2: (No1<No2)               #Lambda Function

No1 = int(input("Enter First Number :"))
No2 = int(input("Enter Second Number :"))

result = CheckEven(No1,No2)

if result == True:
    print(f"The Minimum number is First :{No1}")

else:
    print(f"The Minimum Number is Second :{No2}")


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\PythonApplications\Assignment-14>python Assignment-14-Q-4.py
#Enter First Number :23
#Enter Second Number :12
#The Minimum Number is Second :12