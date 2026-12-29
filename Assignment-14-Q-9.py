#Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda No1, No2: (No1 * No2)              #Lambda Function

No1 = int(input("Please Enter First Number :"))
No2 = int(input("Please Enter Second Number :"))


result = Multiplication(No1, No2)

print("Multiplication is :", result)


#OUTPUT:
#D:\Python\Assignment-14>python Assignment-14-Q-9.py
#Please Enter First Number :2
#Please Enter Second Number :2
#Multiplication is : 4