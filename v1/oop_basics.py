"""Object-Oriented Programming basics in Python."""


class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return f"{self.name} makes a sound."

    def describe(self):
        return f"{self.name} is {self.age} years old."


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        return f"{self.name} barks!"


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return f"{self.name} meows!"


animals = [
    Dog("Rex", 5, "Labrador"),
    Cat("Whiskers", 3, "Black"),
    Dog("Buddy", 2, "Poodle"),
]
for a in animals:
    print(a.describe())
    print(a.speak())