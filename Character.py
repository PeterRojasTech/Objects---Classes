#-------Blue Print for Characters----------------------------------------------------------------------------------

#Stores where all the characters attributes will be
class Character:
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2 

#-------Info of Characters----------------------------------------------------------------------------------

    #Show info of all Characters
    def show_info(self):
        print(f"{self.name} | {self.role} | Health: {self.health} | Attack Power: {self.attack_power} | Potion: {self.potions}")
    
    #Allows characters to attack eachother + not allowing more attacks when one is knocked out
    def attack(self, target):
        if self.health == 0:
            print (f"{self.name} is knocked out and cannot attack")
        elif target.health == 0:
            print(f"{target.name} is already knocked out and cannot be attack!")
        else:
            target.health = target.health - self.attack_power
            if target.health < 0:
                target.health = 0
            print(f"{self.name} attacks {target.name} for {self.attack_power} damage!")
            print(f"{target.name} has {target.health} health remaining.")
            if target.health == 0:
                print(f"{target.name} was knocked out")

    #Allows Characters to use potions while having limits when one is full health or no potions in inventory
    def use_potion(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and cannot use a potion.")
        elif self.health == 100:
            print(f"{self.name} is already at full health.")
        elif self.potions == 0:
            print(f"{self.name} has no potions left.")
        else:
            self.potions = self.potions - 1
            self.health = self.health + 25
            if self.health > 100:
                self.health = 100
            print(f"{self.name} used a potion. Health: {self.health}/100 | Potions left: {self.potions}")

            
    def train(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and needs to rest before training.")
        else:
            self.attack_power = self.attack_power + 5
            if self.attack_power > 50:
                self.attack_power = 50
            print(f"{self.name} trained. Attack power is now {self.attack_power}.")

    def rest(self):
        self.health = self.health + 30
        if self.health > 100:
            self.health = 100
        print(f"{self.name} rested. Health: {self.health}/100")

#---------customization of Characters--------------------------------------------------------------------------------

    def change_name(self, new_name):
        new_name = new_name.strip()
        if new_name == "":
            print("Error: name cannot be blank. Name was not changed.")
        else:
            self.name = new_name
            print("Name updated!")
            self.show_info()

    def change_role(self, new_role):
        new_role = new_role.strip().lower()
        if new_role == "warrior" or new_role == "mage" or new_role == "archer":
            self.role = new_role
            print("Role updated!")
            self.show_info()
        else:
            print("Error: role must be warrior, mage, or archer. Role was not changed.")

    def change_attack_power(self, new_power):
        if isinstance(new_power, int) and new_power >= 1 and new_power <= 50:
            self.attack_power = new_power
            print("Attack power updated!")
            self.show_info()
        else:
            print("Error: attack power must be a whole number from 1 to 50. Attack power was not changed.")



