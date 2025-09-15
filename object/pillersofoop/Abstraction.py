#abstraction: hiding complex implementation 
# details and showing only essential features

class Bike:
    acceleration = False   
    clutch = False
    brake = False

    def start(self):
        self.acceleration = True
        self.clutch = True
        self.brake = False
        print("Bike started")

b1 = Bike()
b1.start()                                       
