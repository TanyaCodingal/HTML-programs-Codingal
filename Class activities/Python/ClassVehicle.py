class Vehicle :
    def __init__ (self, max_speed, mileage) :
        self.max_speed=max_speed
        self.mileage=mileage
obj=Vehicle(200,30)
print("Maximum speed of vehicle :",obj.max_speed,"\nMileage of vehicle :",obj.mileage)