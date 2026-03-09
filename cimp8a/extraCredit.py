print("Even or Odd Checker")
print()
def even_odd(num):
    isEven = True
    if num % 2 == 0:
        isEven = True
    elif num % 2 == 1:
        isEven = False
    return isEven
        
def main():
    again = "y"
    while again.lower() == "y":
        num = int(input("Enter an integer: "))
        output = even_odd(num)
        if output == True:
            print("You have chosen an even number.")
        elif output == False:
            print("You have chosen an odd number.")
        print()
        again = input("Would you like to play again (y/n): ")
        print()
    print("See ya")
main()