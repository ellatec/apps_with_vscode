#!/usr/bin/env python3
"""
author: Ella Dlima
date: 2/22/26
description: this contains functions for converting temp between degrees 
Fahrenheit and degrees Celsius
"""
def to_celsius(fahrenheit):
    """
    The function converts degrees Fahrenheit to Celsius
    parameter is the degrees Fahrenheit to convert 
    returns the converted Celsius value
    """
    celsius = (fahrenheit - 32) * 5/9
    return celsius
def to_fahrenheit(celsius):
    """
    The function converts degrees Celsius to Fahrenheit
    parameter is the degrees Celsius to convert
    returns the converted Fahrenheit value
    """
    fahrenheit = celsius * 9/5 + 32
    return fahrenheit
def main():
    for temp in range(0, 212, 40):
        print(f"{temp} Fahrenheit = {round(to_celsius(temp))} Celsius")    
    for temp in range(0, 100, 20):
        print(f"{temp} Celsius = {round(to_fahrenheit(temp))} Fahrenheit")
if __name__ == "__main__":
    main()