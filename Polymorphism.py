class cat:
   
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def info(self):
        print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")
    def make_sound(self):
        print("Miaw!")
class dog:
    def __init__(self, name, age):
        self.name=name
        self.age=age
    def info(self):
        print(f"I am a dog. My name is {self.name}. I am {self.age} years old.")
    def make_sound(self):
        print("Woof!")
obj=cat("Mango", 4)
obj2=dog("Max",7)

for animal in(obj,obj2):
    animal.make_sound()
    animal.info()
