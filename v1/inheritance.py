class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def info(self):
        return f"{self.year} {self.brand}"


class Car(Vehicle):
    def __init__(self, brand, year, doors):
        super().__init__(brand, year)
        self.doors = doors

    def info(self):
        return f"{super().info()} car with {self.doors} doors"


class SportsCar(Car):
    def __init__(self, brand, year, doors, top_speed):
        super().__init__(brand, year, doors)
        self.top_speed = top_speed

    def info(self):
        return f"{super().info()} (sports car, top speed: {self.top_speed} km/h)"


v = Vehicle("Generic", 2020)
c = Car("Toyota", 2022, 4)
s = SportsCar("Ferrari", 2024, 2, 320)
print(v.info())
print(c.info())
print(s.info())
print("Is SportsCar a Vehicle?", isinstance(s, Vehicle))
