#Write a lambda function which accepts one number and returns cube of that number.
CUBE=lambda No:(No**3)               #Lambda Function

def Cube():
    result=CUBE(int(input("Enter any number :")))
    print("CUBE is :", result)

def main():
    Cube()

if __name__ == "__main__":
    main()