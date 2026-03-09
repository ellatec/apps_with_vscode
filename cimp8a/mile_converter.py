#!/usr/bin/env python3
print("Hike Calculator")
print()
def mile_convert(mile):
    output = mile * 5280
    return int(output)
def main():
    mile = float(input("How many miles did you walk? "))  
    result = mile_convert(mile)  
    print(f"You walked {result} feet.")
main()