# Area perimeter
# Author: JJ Lee
# Date: 31-10-2025
# Version 1

name = input("What is your name? ")
print(f"Hi {name}, I will be your area and perimeter calcuator today. \n")

num_error = "Enter a number MORE than ZERO. \n"
word_error = "Please enter a NUMBER that is more than zero. \n"

while True:
    # Width
    try:
        width = float(input("Please your width in meters: "))
        
        if width > 0:
            break
        else:
            print(num_error)
    except ValueError:
        print(word_error)

while True:
    # Length
    try:
        length = float(input("Please your length in meters: "))
        
        if length > 0:
            break
        else:
            print(num_error)
    except ValueError:
        print(word_error)

area = width * length
perimeter = (width + length) * 2

print(f"Your area was {area} and your perimeter was {perimeter}. \n")