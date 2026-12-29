#Write a function which accepts one no & returns square of that no.
SQUARE=lambda No:(No**3)               #Lambda Function

def Square():
    result=SQUARE(int(input("Enter any number :")))
    print("CUBE is :", result)

def main():
    Square()

if __name__ == "__main__":
    main()