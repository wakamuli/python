#PARROT PROJECT
class Parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=Parrot("blu",10)
woo=Parrot("woo",15)

print("Blu is a {}".format(blu.species))
print("woo is also a {}".format(woo.species))

print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(woo.name, woo.age))

#CLASS VEHICLE PROJECT

class Vehicle:

    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage

ModelX=Vehicle(240,18)

print("ModelX speed:", ModelX.max_speed)
print("ModelX mileage:", ModelX.mileage)

#STUDENT CLASS

class Student:
    grade=10
    print("Hi i am a student", grade)

ob=Student()

