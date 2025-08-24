# Parent Class
class Character:
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def introduce(self):
        print(f"I am {self.name}, and my power is {self.power}!")

# Child Class (inherits from Character)
class Superhero(Character):
    def __init__(self, name, power, weapon):
        super().__init__(name, power)  # call parent constructor
        self.weapon = weapon

    def attack(self):
        print(f"{self.name} attacks using {self.weapon}!")

# Another Child Class
class Villain(Character):
    def __init__(self, name, power, weakness):
        super().__init__(name, power)
        self.weakness = weakness

    def taunt(self):
        print(f"{self.name}: You cannot stop me, I am unstoppable! (But my weakness is {self.weakness} 😢)")
        

# Create Objects
hero1 = Superhero("Ironman", "Tech Genius", "Suit")
villain1 = Villain("Thanos", "Infinity Stones", "Arrogance")

# Test
hero1.introduce()
hero1.attack()

villain1.introduce()
villain1.taunt()
