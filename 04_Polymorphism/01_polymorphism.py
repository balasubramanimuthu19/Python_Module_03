
# 1. METHOD OVERRIDING

print("1. METHOD OVERRIDING")

class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# 2. DUCK TYPING

print("\n2. DUCK TYPING")

class Car:
    def move(self):
        print("Car is moving")

class Bike:
    def move(self):
        print("Bike is moving")


def vehicle(obj):
    obj.move()


car = Car()
bike = Bike()

vehicle(car)
vehicle(bike)


# 3. OPERATOR OVERLOADING

print("\n3. OPERATOR OVERLOADING")

class Addition:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __add__(self, other):
        return self.a + other.a


obj1 = Addition(10, 20)
obj2 = Addition(30, 40)

result = obj1 + obj2

print("Addition:", result)
