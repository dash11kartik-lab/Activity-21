print("Select your Ride: ")
print("1. Bike")
print("2. Car")
choice=int(input("Enter your choice: "))
if choice==1:
    print("Select type of Bike: ")
    print("1. Mountain Bike")
    print("2. Road Bike")
    choice2=int(input("Enter your choice : "))
    if choice2==1:
        print("congratulations you have selected a mountain bike")
    else:
        print("congratulations you have selected a road bike")
else:
    print("Select type of Car")
    print("1 Electric car")
    print("2 Taxi")
    choice3=int(input("Enter your choice "))
    if choice3==1:
        print("congratulations you have selected a electric car")
    else:
        print("congratulations you have selected a taxi")