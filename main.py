from items import Weapon, Potion
from heroes import Warrior, Mage, Rogue, Hero
from battle import team_attack


def main():
    # Створюємо героїв
    aragorn = Warrior("Арагорн")
    gandalf = Mage("Гендальф")
    legolas = Rogue("Леголас")

    # Наповнюємо інвентарі
    sword = Weapon("Дворучний меч", weight=6.5, damage_bonus=12)
    aragorn.inventory.add_item(sword)
    aragorn.equip(sword)
    aragorn.inventory.add_item(Potion("Велике зілля лікування", weight=0.5, heal_amount=50))

    staff = Weapon("Посох світла", weight=2.0, damage_bonus=8)
    gandalf.inventory.add_item(staff)
    gandalf.equip(staff)
    gandalf.inventory.add_item(Potion("Зілля життя", weight=0.5, heal_amount=40))

    daggers = Weapon("Парні кинджали", weight=1.5, damage_bonus=10)
    legolas.inventory.add_item(daggers)
    legolas.equip(daggers)

    party = [aragorn, gandalf, legolas]
    boss = Hero("Дракон Ігніс", hp=260, base_damage=35)

    # Симуляція 2 раундів
    for round_num in range(1, 3):
        print(f"\n=== РАУНД {round_num} ===")
        team_attack(party, boss)
        if boss.is_alive():
            print(f"\n--- Хід боса ({boss.name}) ---")
            aragorn.take_damage(boss.base_damage)


if __name__ == "__main__":
    main()