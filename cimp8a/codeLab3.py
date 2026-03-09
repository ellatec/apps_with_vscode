#! /usr/bin/env python3

import random 

def display_header():
    print("BLACKJACK!")
    print("Blackjack payouts 3:2")
    print("Enter 'x' for bet amount to exit")
    print()

def get_starting_amount():
    player_money = float(input("Starting player money: "))
    print()
    return player_money

def play_hand():
    value = random.randint(1, 100)
    if value > 95:
        return "b"
    elif value > 58:
        return "w"
    elif value > 49:
        return "p"
    else: 
        return "l"


def main():
    display_header()
    player_money = get_starting_amount()
    while True:
        bet_amount = input("Bet Amount: ")

        if bet_amount == "x":
            break

        bet_amount = float(bet_amount)

        hand_result = play_hand()
        if hand_result == "b":
            player_money += bet_amount * 1.5
            print("You got a Blackjack!")
        elif hand_result == "w":
            player_money += bet_amount
            print("you won")
        elif hand_result == "l":
            print("you lost")
            player_money -= bet_amount
        else:
            print("you pushed")

        print("Money:", round(player_money, 2))
        print()
    print("Bye")
main()