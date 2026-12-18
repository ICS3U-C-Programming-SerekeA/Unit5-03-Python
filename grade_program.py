#!/usr/bin/env python3
# Created by: sereke asfeday
# Created on: 09, December 2026
# This program asks the user for their level and then it gives them their grade estimate.
print(
    "This is Grade Program. Enter the level (1- to 4+) you want converted to percentage your level."
)


def calc_mark(level):
    # Here is where we get user input and calculate the grade based on the level

    if level == "4+":
        return "97.5%"
    elif level == "4":
        return "90.5%"
    elif level == "4-":
        return "83.0%"
    elif level == "3+":
        return "78.0%"
    elif level == "3":
        return "74.5%"
    elif level == "3-":
        return "71.0%"
    elif level == "2+":
        return "68.0%"
    elif level == "2":
        return "64.5%"
    elif level == "2-":
        return "61.0%"
    elif level == "1+":
        return "58.0%"
    elif level == "1":
        return "54.5%"
    elif level == "1-":
        return "51.0%"
    else:
        print(f" {level} is not a valid level.")


def main():
    # This function is the main function of the program
    level = input("Enter your level (1- to 4+): ")
    mark = calc_mark(level)
    print(f"The median estimated percentage is: {mark}")


if __name__ == "__main__":
    main()
