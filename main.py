import random




import time
timestamp= int(time.strftime(' %H', time.localtime(time.time())))

a=(input("Enter your name:"))
if timestamp >=0 and timestamp <=12:
    print("\nGood Morning!",a)
elif timestamp >=12 and timestamp <=18:
    print("\nGood Afternoon!",a)
elif timestamp >=18 and timestamp <=21:
    print("\nGood Evening!",a)
elif timestamp >=21 and timestamp <=30:
    print("\nGood Night!",a)
heading = "Welcome to Snake, Water and Gun Game"
centered_heading = heading.center(50, "-")
print(centered_heading)

Rules=['\nChose 0 to exit\nChose 1 for Snake\nChose 2 for Water\nChose 3 for Gun\nSnakes wins from water but lose from gun\nWater wins from gun but lose from snake\nGun win from snake but lose from water\n']
for rule in Rules:
    print(rule)

p = 0
c = 0
r = -1
while True:
    r=r+1
    print(f"Number of rounds played: {r}")
    option = [1, 2, 3]
    chosen = int(random.choice(option))
    choice = int(input("Enter your choice:"))
    a = ''
    if chosen == 1:
        a = "Snake"
    if chosen == 2:
        a = "Water"
    if chosen == 3:
        a = "Gun"

    if choice == 1:
        b = "Snake"
    if choice == 2:
        b = "Water"
    if choice == 3:
        b = "Gun"
    if choice > 3 or choice < 0:
        print("Invalid choice\nStart Again!")
        break
    if choice==0:
        print(f"\nYours Points: {p}\nComputer\'s Points:{c}")
        if p<c:
            print("\nComputer\'s wins!")
        elif p==c:
            print("Draw!")
        else:
            print("\nYou won!")
        print(f"Number of rounds played: {r}")

        break
    print(f"\nComputer\'s choice: {a}\n Your\'s choice: {b}")


    if chosen == 2 and choice == 1:
        p=p+1
    elif chosen == 3 and choice == 2:
        p=p+1
    elif chosen == 1 and choice == 3:
        p=p+1
    elif chosen == 1 and choice == 2:
        c=c+1
    elif chosen == 3 and choice == 1:
        c=c+1
    elif chosen == 2 and choice == 3:
        c=c+1
    elif chosen == choice:
        pass
    else:
        pass

    print(f"\nYours Points: {p}\nComputer\'s Points:{c}")
    print('Snakes drinks Water\nYou win!') if chosen == 2 and choice == 1 else print("")
    print('Gun kills Snake\nYou win!') if chosen == 1 and choice == 3 else print("")
    print('Water stopped Gun\nYou win!') if chosen == 3 and choice == 2 else print("")
    print('Snakes drinks water\nYou Lose!') if chosen == 1 and choice == 2 else print("")
    print('Gun kills Snake\nYou Lose!') if chosen == 3 and choice == 1 else print("")
    print('Water stopped Gun\nYou Lose!') if chosen == 2 and choice == 3 else print("")
    print('Draw!') if chosen == choice else print("")



