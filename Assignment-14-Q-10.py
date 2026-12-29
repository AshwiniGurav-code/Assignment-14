#Write a lambda function which accepts three numbers and returns largest number.

Largest = lambda No1, No2, No3: max(No1, No2, No3)

No1 = int(input("Please Enter First Number :"))
No2 = int(input("Please Enter Second Number :"))
No3 = int(input("Please Enter Third Number :"))

result = Largest(No1,No2,No3)

print(f"Largest Number is :",result)


#OUTPUT:
#D:\Python\Assignment-14>python Assignment-14-Q-10.py
#Please Enter First Number :23
#Please Enter Second Number :11
#Please Enter Third Number :43
#Largest Number is : 43