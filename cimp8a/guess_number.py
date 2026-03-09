#!/usr/bin/env python3
import random
limit = 10
def title():
    print("Guess the number!")
    print()
def play_g():
    number = random.randint(1, limit)
    print(f"I\'m thinking of a number from 1 to {limit}")
    count = 1
    while True: 
        guess = int(input("Your guess: "))
        if guess < number:
            print("Too low")
            count += 1
        elif guess > number:
            print("Too high")
            count += 1
        elif guess == number: 
            print(f"You guess it in {count} tries \n")
            break
def main():
    title()
    again = "y"
    while again.lower() == "y":
        play_g()
        again = input("Would you like to play again? (y/n): ")
        print()
    print("See ya")

main()