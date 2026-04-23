#polyporphism on vehicles
class BMW:
    def __init__(self,max_speed,fuel_type):
        self.max_speed = max_speed
        self.fuel_type = fuel_type
    def display(self):
        print("Here's some info about our BMW:",self.maxspeed, self.fuel_type)
class Ferrari:
    def __init__(self,mileage,colour):
        self.mileage = mileage
        self.colour = colour
    def display(self):
        print("Here's some info about our Ferrari:", self.mileage, self.colour)
max_speed = int(input("Enter the maximum speed of bmw:"))
fuel_type = input("Enter the type of fuel of bmw:")
mileage = int(input("Enter the mileage of ferrari:"))
colour = input("Enter the colour of ferrari:")   
vehc1 =BMW(max_speed,fuel_type)
vehc2 = Ferrari(mileage,colour) 
for car in(vehc1,vehc2):
    print()