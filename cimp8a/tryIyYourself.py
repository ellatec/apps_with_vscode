print("Tip Calculator")
print()
cost = float(input("Cost of meal: "))
for percent in range(15, 26, 5):
    tip = cost * (percent/100)
    total = cost + tip

    print(f"{percent}%")
    print(f"Tip amount:    {tip: 6.2f}")
    print(f"Total amount:   {total: 6.2f}")
    print()