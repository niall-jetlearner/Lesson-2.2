class Car():
    brand = ""
    speed = ""

    def __init__(self):
        print("Making a car")

    def give_details(self):
        self.brand = input("What is the car brand?: ")
        self.speed = int(input("What is the speed?: "))

    def accelerate(self):
        self.speed += 10

    def show_details(self):
        print(self.brand)
        print(self.speed)

car1 = Car()
car1.give_details()
car1.accelerate()

car1.show_details()
