print("Select your ride: ")
print("1. Bike")
print("2. Car")

#take input of number 1 or 2
#select your ride
choice = int(input("Enter your choice: "))

#user entering option 1
if(choice == 1): #condition 1 outer if statement
 print( "what type of bike? ")
 print("1. Scooty\n")
 print("2. Scooter\n")

 #Condition for selecting the type of bike
 bikechoice=int(input("Enter your bike choice: "))
 if bikechoice==1: #inner if statement
  print("You have selected Scooty")
 else:
  print("You have selected Scooter")

 #User entering option 2
elif(choice == 2): #outer elif statement
 print("what type of Car?")
 print("1. sedan")
 print("2. xUV")
 carchoice=int(input("Enter your car choice: "))

 if carchoice == 1: #inner if statement
 #condition for selecting the type of car
  print("You have selected sedan")
 else:
  print("You have selected xUV")

else: #outer else statement
 print("wrong choice!")
    
    