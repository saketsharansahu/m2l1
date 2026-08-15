#select your ride
print("select your ride")
print("1. bike")
print("2. car")

choice = int(input("enter your ride choice"))
if choice == 1:
    print("what type of bike do you want ")
    print("1. scooty")
    print("2. scooter")
    choice1 = int(input("enter your choice"))
    if choice1 == 1:
        print("you have chosen a activa")
    else:
        print("you have chosen a scooter")
elif choice == 2:
    print("what kind of car do you want")
    print("1. bmw")
    print("2. rolls - royce")
    choice2 = int(input("enter your car choice"))
    if choice2 == 1:
        print("enjoy your ride in bmw")
    else:
        print("enjoy tour ride in rolls - royce")
else:
    print("wrong choice")
