class Item:
    def __init__(self, name: str, weight: float):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} ({self.weight} кг)"


class Weapon(Item):
    def __init__(self, name: str, weight: float, damage_bonus: int):
        super().__init__(name, weight)
        self.damage_bonus = damage_bonus


class Potion(Item):
    def __init__(self, name: str, weight: float, heal_amount: int):
        super().__init__(name, weight)
        self.heal_amount = heal_amount