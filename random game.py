import random as r
while True:
    number = input("Please enter a number between 1-10: ")
    if not number.isdigit():
        print("Please enter a valid number. ")
        continue
    if int(number) == r.random(1,10):
        print("you won")
    else:
        print("you lose")