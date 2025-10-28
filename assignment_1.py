class Dog:
    def __init__(self, name, age): 
        self.name = name
        self.age = age
        
    def bark(self):
        return "Woof! Woof!"
    
    def celebrate_birthday(self):
        self.age += 1
        return f"Happy Birthday, {self.name}! You are now {self.age} years old."
    
    def get_info(self):
        return f"{self.name} is {self.age} years old."
    
dog_name = input("What's the name of your dog?: ")
dog_age = int(input("How old is your dog?: "))

my_dog = Dog(dog_name, dog_age)

print(my_dog.bark())
print(my_dog.celebrate_birthday())
print(my_dog.get_info())