import random

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    

class Move:
    def __init__(self):
        self.x = random.randint(-50, 50)
        self.y = random.randint(-50,50)
        self.direction = random.choice(["Left", "Right"])
        self.height = random.randint(0,100)


class Cat(Animal, Move):
    def __init__(self, name, age ):
        Animal.__init__(self, name, age)
        Move.__init__(self)

    def info(self):
        print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Meow")

    def run(self, x, y):
        self.x += x
        self.y += y
    
    def get_position(self):
        return(self.x, self.y)


class Dog(Animal, Move):
    def __init__(self, name, age):
        Animal.__init__(self, name, age)
        Move.__init__(self)   

    def info(self):
        print(f"I am a dog. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Bark")

    def run(self, x, y):
        self.x += x
        self.y += y

    def get_position(self):
        return(self.x, self.y)


class Bird(Animal, Move):
    def __init__(self, name, age):
        Animal.__init__(self, name, age)
        Move.__init__(self)

    def info(self):
        print(f"I am a bird. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Tweet")
    
    def fly(self, height, direction):
        self.direction = direction
        self.height += height

    def get_position(self):
        return(self.direction, self.height)    





cat1 = Cat("Kitty", 2.5)
dog1 = Dog("Fluffy", 4)
bird1 = Bird("Koko", 3)


for animal in (cat1, dog1, bird1):
    animal.make_sound()
    animal.info()
    cat1.run(3,3)
    bird1.fly(10, "Left")
    print(animal.get_position())
