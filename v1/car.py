class Car:
    def __init__(self, tank_capacity):
        self.tank_capacity = tank_capacity
        self.fuel_level = 0

    def refuel(self, amount):
        if amount < 0:
            print("Cannot refuel with a negative amount.")
            return
        if self.fuel_level + amount > self.tank_capacity:
            print("Cannot refuel beyond tank capacity.")
            self.fuel_level = self.tank_capacity
        else:
            self.fuel_level += amount

    def drive(self, distance):
        fuel_needed = distance * 0.1  
        if fuel_needed > self.fuel_level:
            print("Not enough fuel to drive the desired distance.")
            return
        self.fuel_level -= fuel_needed


car = Car(50)  
car.refuel(30)  
print(f"Fuel level after refueling: {car.fuel_level} liters")  
car.drive(100)  
print(f"Fuel level after driving: {car.fuel_level} liters")
