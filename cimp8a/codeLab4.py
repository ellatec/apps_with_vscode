#! /usr/bin/env python3

import random 

def display_header():
    print("BLACKJACK!")
    print("Blackjack payouts 3:2")
    print("Enter 'x' for bet amount to exit")
    print()

def get_starting_amount():
    while True: 
        player_money = float(input("Starting player money: "))
        if 5 <= player_money <= 10000:
            print()
            return player_money
        else:
            print("Invalid amount. Must be between 5 and 10,000. Please try again.")

def get_bet_amount(player_money):
    while True:
        bet_amount = input("Bet Amount: ")
        if bet_amount == "x":
            return bet_amount
        bet_amount = float(bet_amount)
        if bet_amount < 5:
            print("The minimum bet is 5. Please try again.")
        elif bet_amount > 1000:
            print("The maximum bet is 1000. Please try again.")
        elif bet_amount > player_money:
            print("You don't have enough to cover that bet. Please try again")
        else:
            print()
            return bet_amount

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
        bet_amount = get_bet_amount(player_money)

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