class Vehicle:
    def __init__(self, brand, speed, fuel_type):
        self.brand = brand
        self.speed = speed
        self.fuel_type = fuel_type

    def move(self):
        return "The vehicle is moving"

    def info(self):
        return f"{self.brand} uses {self.fuel_type} and goes up to {self.speed} km/h"

    def __str__(self):
        return f"Vehicle(brand={self.brand}, speed={self.speed}, fuel={self.fuel_type})"


class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type, doors):
        super().__init__(brand, speed, fuel_type)
        self.doors = doors

    def move(self):  
        return f"{self.brand} car is driving on the road"

    def honk(self):
        return "Beep beep!"


class Motorcycle(Vehicle):
    def __init__(self, brand, speed, fuel_type, has_sidecar):
        super().__init__(brand, speed, fuel_type)
        self.has_sidecar = has_sidecar

    def move(self): 
        return f"{self.brand} motorcycle is speeding on the highway"

    def wheelie(self):
        return f"{self.brand} is doing a wheelie!"