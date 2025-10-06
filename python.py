import random
val = random.randint(1,10)
value = 0
while value != val:
    value = int(input("enter the number: "))
    if value == val:
        print("you won!")
        break
    else:
        print(val, "Try again")