from domain.character import Character

if __name__ == "__main__":
    hero=Character("Aria",100,15)
    goblin=Character("Goblin",30,5)

    knight = Character("Kael", 120, 18)
    orc = Character("Grom", 90, 14)

    print(hero.describe())
    print(goblin.describe())

    hero.attack(goblin)
    print(goblin.describe())

    for round_num in range(1,4):
        print(f"\n -- Round {round_num} ---")
        knight.attack(orc)             # Reason behind this is to #
        orc.attack(knight)
        print(f"Status: {knight.name} ({knight.health} HP) | {orc.name} ({orc.health} HP)")

    