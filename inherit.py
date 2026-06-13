class Animal:
  def __init__ (self, name):
      self.name = name

  def speak(self):
   print(f"{self.name} makes a sound")


class Dog(Animal):
  def __init__(self, name, breed):
    # Using super() to call the constructor of the parent class
    super().__init__(name)
    self.breed = breed

  def speak(self):
# Calling the parent's speak method using super()
   super().speak()
   print(f"{self.name} barks. It is a {self.breed}")



dog = Dog("Buddy", "Golden Retriever")
dog.speak()