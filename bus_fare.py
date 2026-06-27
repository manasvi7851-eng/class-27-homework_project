class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
    def displaymessage(self):
        print(f"Car's name is {self.name},their max speed is {self.max_speed} and the mileage is {self.mileage}")
class bus(vehicle):
    def __init__(self,name,max_speed,mileage,cost,driver):
       vehicle.__init__(self,name,max_speed,mileage)
       self.cost = cost
       self.driver = driver
object1 = bus("Volvo",90,460,180000,"David")
object1.displaymessage()
print(f"The cost is {object1.cost} and the driver's name is {object1.driver}")