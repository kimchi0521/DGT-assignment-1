# Area perimeter
# Author: JJ Lee
# Date: 7-11-2025
# Version 2

name = input("What is your name? ")
print(f"Hi {name}, I will be your area and perimeter calcuator today. \n")

num_error = "Enter a number MORE than ZERO. \n"
word_error = "Please enter a NUMBER that is more than zero. \n"

keep_going = ""
while keep_going == "":
    while True:
        # Width
        try:
            width = float(input("Please your width in meters: "))

            if width > 0:
                print(f"Your width is {width}m. \n")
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
               print(f"Your length was {length}m. \n")
               break
            else:
              print(num_error)
        except ValueError:
         print(word_error)

    area = width * length
    perimeter = (width + length) * 2

    print(f"Your area was {area}m and your perimeter was {perimeter}m. \n")
    
    keep_going = input("Do you want to go again? Press <ENTER> to run the calculator again. \n")

print("Thank you for using the area and perimeter calculator.")
