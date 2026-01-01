# 1) Write code to develop a class called Circle which contains the following public attributes and methods. Decide 
# appropriate attributes/parameters and return types. 
# • Attributes: radius and color 
# • Methods:  
# o setRadius(r): sets radius value to r 
# o getRadius(): returns radius value 
# o setColor(c): sets color name to c 
# o getColor(): returns color name 
# o getCircumference(): returns circumference of the circle 
# o getArea(): returns area of the circle 
# Instantiate necessary objects to test the functionality of this class.

# class Circle:
#     radius =""
#     color =""

#     def setRadius(self,r):
#         self.radius=r
    
#     def setColor(self,c):
#         self.color=c
    
#     def getRadius(self):
#         return self.radius
    
#     def getColor(self):
#         return self.color
    
#     def getCircumference(self):
#         return 2*3.14*self.radius
    
#     def getArea(self):
#         return 3.14*self.radius*self.radius

# c1=Circle()
# c1.setRadius(10)
# c1.setColor("red")
# print(c1.getRadius())
# print(c1.getColor())
# print(c1.getCircumference())
# print(c1.getArea())

# ===============================================================================================================

# 2) Write code to develop a class BankAccount that supports the following methods: 
# • withdraw(): takes an amount as input from user and withdraws it from the balance 
# • deposit(): takes an amount as input from user and adds it to the balance 
# • balance(): returns the balance on the account 
# Make all the methods public and decide appropriate parameter(s) and return types wherever needed. Also create 
# appropriate public attributes. Instantiate necessary objects to test the functionality of this class.

# class BankAccount:
#     balance=0
#     def withdraw(self,amount):
#         self.balance=self.balance - amount
#         return self.balance
#     def deposit(self,amount):
#         self.balance=self.balance + amount
#         return self.balance
#     def Total(self):
#         return self.balance

# b1=BankAccount()
# b1.deposit(1000)
# b1.withdraw(500)
# print(b1.Total())

# ===============================================================================================================

# 3) Repeat problem 2, making all attributes private. Make appropriate changes in the code wherever needed. 

# class BankAccount:
#     __balance=0
#     def withdraw(self,amount):
#         self.__balance=self.__balance - amount
#         return self.__balance
#     def deposit(self,amount):
#         self.__balance=self.__balance + amount
#         return self.__balance
#     def Total(self):
#         return self.__balance

# b1=BankAccount()
# b1.deposit(1000)
# b1.withdraw(500)
# print(b1.Total())

# ==============================================================================================

# 4) Write code to implement class Worker that supports two private attributes hoursWorked and wageRate, and 
# the following public methods: 
# • setHoursWorked(h): sets hoursWorked to h 
# • changeRate(r): changes the worker’s pay rate to the new hourly rate r 
# • pay(): returns the pay as product of hoursWorked and wageRate 
# Instantiate necessary objects to test the functionality of this class. 

# class Worker:
#     __hoursWorked=0
#     __wageRate=0
#     def setHoursWorked(self,h):
#         self.__hoursWorked=h
#     def changeRate(self,r):
#         self.__wageRate=r
#     def pay(self):
#         return self.__hoursWorked*self.__wageRate

# w1=Worker()
# w1.setHoursWorked(10)
# w1.changeRate(100)
# print(w1.pay())

# ===================================================================================================

# 5) Repeat problem 4, adding constructor to initialize the attributes. Also set attributes’ default values. 

# class Worker:
#     def __init__(self):
#         self.__hoursWorked=0
#         self.__wageRate=0
#     def setHoursWorked(self,h):
#         self.__hoursWorked=h
#     def changeRate(self,r):
#         self.__wageRate=r
#     def pay(self):
#         return self.__hoursWorked*self.__wageRate

# w1=Worker()
# w1.setHoursWorked(10)
# w1.changeRate(100)
# print(w1.pay())

# ==========================================================================================================

# 6) Write code to develop a class named Vehicles having three private attributes noOfWheels, color and modelNo; 
# define related constructor and public getter/setter methods. Use appropriate types for all attributes, method 
# parameters and return values wherever needed. Instantiate necessary objects to test the functionality of this class. 

# class Vehicles:
#     def __init__(self,noOfWheels,color,modelNo):
#         self.__noOfWheels=noOfWheels
#         self.__color=color
#         self.__modelNo=modelNo

#     def getNoOfWheels(self):
#         return self.__noOfWheels

#     def getColor(self):
#         return self.__color

#     def getModelNo(self):
#         return self.__modelNo

#     def setNoOfWheels(self,noOfWheels):
#         self.__noOfWheels=noOfWheels

#     def setColor(self,color):
#         self.__color=color

#     def setModelNo(self,modelNo):
#         self.__modelNo=modelNo

# v1=Vehicles(4,"red",1234)
# print(v1.getNoOfWheels())
# print(v1.getColor())
# print(v1.getModelNo())

# v1.setNoOfWheels(6)
# v1.setColor("blue")
# v1.setModelNo(5678)
# print(v1.getNoOfWheels())
# print(v1.getColor())
# print(v1.getModelNo())

# ===========================================================================================================

# 7) Write code to develop a class Engine having private attributes engineNo and dateOfManufacture, along 
# with appropriate constructor and public getter/setter methods. Decide appropriate types for all attributes, method 
# parameters and return values for this new class.  

# class Engine:
#     def __init__(self,engineNo,dateOfManufacture):
#         self.__engineNo=engineNo
#         self.__dateOfManufacture=dateOfManufacture
#     def getEngineNo(self):
#         return self.__engineNo
#     def getDateOfManufacture(self):
#         return self.__dateOfManufacture
#     def setEngineNo(self,engineNo):
#         self.__engineNo=engineNo
#     def setDateOfManufacture(self,dateOfManufacture):
#         self.__dateOfManufacture=dateOfManufacture

# e1=Engine(1234,"01/01/2020")
# print(e1.getEngineNo())
# print(e1.getDateOfManufacture())
# e1.setEngineNo(5678)
# e1.setDateOfManufacture("01/01/2021")
# print(e1.getEngineNo())
# print(e1.getDateOfManufacture())

# ===========================================================================================================

# 8) Write code to create a class that imitates part of the functionality of the basic data type int. Call the class Int (note 
# different capitalization). The only data in this class is an int variable. Include methods to initialize an Int to any 
# value (0 being default), to change it anytime and to display it, and to add two Int values. Write a program that 
# exercises this class by creating one uninitialized and two initialized Int values, adding the two initialized values and 
# placing the response in the uninitialized value, and then displaying this result. 

# class Int:
#     __value=0
#     def __init__(self,value=0):
#         self.__value=value
#     def setValue(self,value):
#         self.__value=value
#     def getValue(self):
#         return self.__value
#     def add(self,value):
#         self.__value=self.__value+value
#     def display(self):
#         print(self.__value)

# i1=Int()
# i2=Int(10)
# i3=Int(20)
# i1.add(i2.getValue())
# i1.add(i3.getValue())
# i1.display()

# ===========================================================================================================

# 9) Imagine a tollbooth at a bridge. Cars passing by the booth are expected to pay a Rs. 50 toll. Mostly they do, but 
# sometimes a car goes by without paying. The tollbooth keeps track of the number of cars that have gone by, and of 
# the total amount of money collected. Write code to model this tollbooth with a class called TollBooth having two 
# attributes: to hold the total number of cars, and to hold the total amount of money collected. A constructor initializes 
# both of these to 0. A method called payingCar() increments the car total and adds Rs. 50 to the cash total. 
# Another method, called nopayCar(), increments the car total but adds nothing to the cash total. Finally, a method 
# function called display() displays the two totals. Include a program to test this class. This program should allow the user to select one key to count a paying car, and another to count a nonpaying car; and any other key to print out 
# the total cars and total cash and then exit.

# class TollBooth:
#     __totalCars=0
#     __totalMoney=0
#     def payingCar(self):
#         self.__totalCars=self.__totalCars+1
#         self.__totalMoney=self.__totalMoney+50
#     def nopayCar(self):
#         self.__totalCars=self.__totalCars+1
#     def display(self):
#         print(self.__totalCars)
#         print(self.__totalMoney)

# t1=TollBooth()
# while True:
#     key=input("Enter key:")
#     if key=="1":
#         t1.payingCar()
#     elif key=="2":
#         t1.nopayCar()
#     elif key=="3":
#         t1.display()
#     else:
#         break 

# ===========================================================================================================

# 10) Write code to create a class called Time that has separate member data for hours, minutes, and seconds. Make 
# constructor to initialize these attributes, with 0 being the default value. Add a method to display time in 11:59:59 
# format. Add another method addTime which takes one argument of Time type and add this time to the current time 
# of the self object. Instantiate two objects t1 and t2 to any arbitrary values, display both the objects, add t2 to t1 
# and display the result. 

# class Time:
#     def __init__(self,hours=0,minutes=0,seconds=0):
#         self.__hours=hours
#         self.__minutes=minutes
#         self.__seconds=seconds
#     def display(self):
#         print(self.__hours,":",self.__minutes,":",self.__seconds)
#     def addTime(self,t2):
#         self.__hours=self.__hours+t2.__hours
#         self.__minutes=self.__minutes+t2.__minutes
#         self.__seconds=self.__seconds+t2.__seconds
#         if self.__seconds>=60:
#             self.__seconds=self.__seconds-60
#             self.__minutes=self.__minutes+1
#         if self.__minutes>=60:
#             self.__minutes=self.__minutes-60
#             self.__hours=self.__hours+1
#         if self.__hours>=24:
#             self.__hours=self.__hours-24

# t1=Time(10,20,30)
# t2=Time(1,2,3)
# t1.display()
# t2.display()
# t1.addTime(t2)
# t1.display()

# ===========================================================================================================

# 11) In ocean navigation, locations are measured in degrees and minutes of latitude and longitude. Thus if you’re lying off 
# the mouth of Papeete Harbor in Tahiti, your location is 149 degrees 34.8 minutes west longitude, and 17 degrees 31.5 
# minutes south latitude. This is written as 149°34.8’ W, 17°31.5’ S. There are 60 minutes in a degree (an older system 
# also divided a minute into 60 seconds, but the modern approach is to use decimal minutes instead). Longitude is 
# measured from 0 to 180 degrees, east or west from Greenwich, England, to the international dateline in the Pacific. 
# Latitude is measured from 0 to 90 degrees, north or south from the equator to the poles. Write code to create a class 
# Angle that includes three member variables: int for degrees, a float for minutes, and a char for the direction letter 
# (N, S, E, or W). This class can hold either a latitude variable or a longitude variable. Write one method to obtain an 
# angle value (in degrees and minutes) and a direction from the user, and a second to display the angle value in 
# 179°59.9’ E format. Also write a three-argument constructor. Write a main program that displays an angle initialized 
# with the constructor, and then, within a loop, allows the user to input any angle value, and then displays the value. 
# You can use the hex character constant ‘\xF8’, which usually prints a degree (°) symbol.

# class Angle:
#     __degrees=0
#     __minutes=0.0
#     __direction=0
#     def __init__(self,degrees=0,minutes=0.0,direction=0):
#         self.__degrees=degrees
#         self.__minutes=minutes
#         self.__direction=direction
#     def getAngle(self):
#         print(self.__degrees,"°",self.__minutes,"'",self.__direction)
#     def setAngle(self,degrees,minutes,direction):
#         self.__degrees=degrees
#         self.__minutes=minutes
#         self.__direction=direction

# a1=Angle()
# while True:
#     a1.getAngle()
#     degrees=int(input("Enter degrees:"))
#     minutes=float(input("Enter minutes:"))
#     direction=input("Enter direction:")
#     a1.setAngle(degrees,minutes,direction)    

# ===========================================================================================================

# 12) Write code to create a class Tracker that includes a data member that holds a serial number for each object created 
# from the class. That is, the first object created will be numbered 1, the second 2, and so on. For this, create a class 
# attribute named count; then, as each object is created, its constructor can examine this count member variable to 
# determine the appropriate serial number for the new object. Add a method that permits an object to report its own 
# serial number. Then write a main program that creates three objects and queries each one about its serial number. 
# They should respond I am object number 2, and so on. 

# class Tracker:
#     __count=0
#     def __init__(self):
#         Tracker.__count+=1
#         self.__count=Tracker.__count
#     def getSerialNumber(self):
#         return self.__count

   
# t1=Tracker()
# t2=Tracker()
# t3=Tracker()

# print("I am object number",t1.getSerialNumber())
# print("I am object number",t2.getSerialNumber())
# print("I am object number",t3.getSerialNumber())

# ===========================================================================================================

# 13) Create a class called Ship that incorporates a ship’s number and location. Use the approach of problem 14 to 
# number each ship object as it is created. Use two variables of the Angle class from problem 13 to represent the 
# ship’s latitude and longitude. A method of the Ship class should get a position from the user and store it in the 
# object; another should report the serial number and position. Write a main program that creates three ships, asks the 
# user to input the position of each, and then displays each ship’s number and position.

# class Angle:
#     def __init__(self):
#         self.degrees = 0
#         self.minutes = 0.0
#         self.direction = ''

#     def get_angle(self, angle_type):
#         self.degrees = int(input(f"Enter {angle_type} degrees: "))
#         self.minutes = float(input(f"Enter {angle_type} minutes: "))
#         self.direction = input(
#             f"Enter {angle_type} direction (N/S/E/W): "
#         ).upper()

#     def display_angle(self):
#         print(f"{self.degrees}° {self.minutes}' {self.direction}", end="")

# class Ship:
#     count = 0  # class attribute for numbering ships

#     def __init__(self):
#         Ship.count += 1
#         self.ship_number = Ship.count
#         self.latitude = Angle()
#         self.longitude = Angle()

#     def get_position(self):
#         print(f"\nEnter position for Ship {self.ship_number}")
#         self.latitude.get_angle("latitude")
#         self.longitude.get_angle("longitude")

#     def report_position(self):
#         print(f"\nShip Number: {self.ship_number}")
#         print("Latitude: ", end="")
#         self.latitude.display_angle()
#         print("\nLongitude:", end=" ")
#         self.longitude.display_angle()
#         print()



# ships = []
    
# for i in range(3):
#     ship = Ship()
#     ship.get_position()
#     ships.append(ship)

#     print("\n--- Ship Positions ---")
#     for ship in ships:
#         ship.report_position()