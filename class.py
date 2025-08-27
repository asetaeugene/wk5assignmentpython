# Base class: Superhero
class Superhero:
    def __init__(self, name, alias, power, universe):
        self.name = name
        self.alias = alias
        self.power = power
        self.universe = universe

    def introduce(self):
        return f"I am {self.alias}, also known as {self.name}, from the {self.universe} universe!"

    def use_power(self):
        return f"{self.alias} uses {self.power}!"

# Subclass: Speedster inherits from Superhero
class Speedster(Superhero):
    def __init__(self, name, alias, universe, max_speed):
        super().__init__(name, alias, "Super Speed", universe)
        self.max_speed = max_speed  # Unique attribute for Speedster

    def use_power(self):
        return f"{self.alias} runs at {self.max_speed} mph with blazing speed!"

# Creating instances
hero1 = Superhero("Bruce Wayne", "Batman", "Intellect & Martial Arts", "DC")
hero2 = Speedster("Barry Allen", "The Flash", "DC", 670000000)

# Using the methods
print(hero1.introduce())
print(hero1.use_power())
print(hero2.introduce())
print(hero2.use_power())
