#pillers of OOP: Inheritance
#Inheritance: Inheritance is a way of creating a new class 
# for using details of an existing class
#parent class: existing class
#child class: new class
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)
        print("Car Year:", self.year)
        print("Battery Size:", self.battery_size)

# c1 = Car("Toyota", "Camry", 2020)


# c1.car_info()


#child class
class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_size):
        super().__init__(brand, model, year)  #calling parent class constructor
        self.battery_size = battery_size

    def car_info(self):  #overriding method
        super().car_info()  #calling parent class method
        # print("Battery Size:", self.battery_size)

ec1 = ElectricCar("Tesla", "Model S", 2021, "100 kWh")
ec1.car_info()


