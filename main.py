from abc import ABC, abstractmethod

class Weapon(ABC):
    @abstractmethod
    def attack(self):
        pass

class Sword(Weapon):
    def attack(self):
        return "наносит удар мечом"

class Bow(Weapon):
    def attack(self):
        return "стреляет из лука"

class Axe(Weapon):
    def attack(self):
        return "рубит топором"

class Fighter:
    def __init__(self):
        self.weapon = None
    
    def change_weapon(self, weapon):
        self.weapon = weapon
        print(f"Боец выбирает {weapon.__class__.__name__.lower()}.")
    
    def attack(self):
        if self.weapon:
            return self.weapon.attack()
        return "атакует без оружия"

class Monster:
    def __init__(self, health=101):
        self.health = health
    
    def take_damage(self):
        self.health -= 50
        if self.health <= 0:
            return "Монстр побежден!"
        return "Монстр ранен!" + f" Осталось {self.health}hp" 

def battle_demo():
    fighter = Fighter()
    monster = Monster()
    
    weapons = [Sword(), Bow(), Axe()]
    
    for weapon in weapons:
        fighter.change_weapon(weapon)
        print(f"Боец {fighter.attack()}.")
        result = monster.take_damage()
        print(result)
        print("-" * 30)
        
if __name__ == "__main__":
    battle_demo()