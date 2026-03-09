#! /usr/bin/env python3
print("BLACKJACK!")
print("Blackjack payouts 3:2")
print("Enter 'x' for bet amount to exit")
player_money = float(input("Starting player money: "))
print()

while True:
    bet_amount = input("Bet Amount: ")

    if bet_amount == "x":
        break

    bet_amount = float(bet_amount)

    hand_result = input("Blackjack, Win, Push, Lose? (b/w/p/l): ")
    if hand_result == "b":
        player_money += bet_amount * 1.5
    elif hand_result == "w":
        player_money += bet_amount
    elif hand_result == "l":
        player_money -= bet_amount

    print("Money:", round(player_money, 2))
    print()
print("Bye")