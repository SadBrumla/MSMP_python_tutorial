class Weapon:
    def __init__(self, name: str, damage_bonus: int):
        self.name = name
        self.damage_bonus = damage_bonus

    def __str__(self):
        # This controls what prints when you pass the object to print()
        return f"{self.name} (+{self.damage_bonus} DMG)"


class Character:
    def __init__(self, name: str, max_hp: int, strength: int):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp  # Starts at full health
        self.strength = strength
        self.weapon = None  # Starts unarmed

    def equip(self, weapon: Weapon):
        self.weapon = weapon
        print(f"{self.name} equipped {self.weapon}!")

    def get_total_attack(self) -> int:
        # Base strength + weapon bonus (if holding one)
        bonus = self.weapon.damage_bonus if self.weapon else 0
        return self.strength + bonus

    def attack(self, target: "Character"):
        damage = self.get_total_attack()
        target.hp = max(0, target.hp - damage)  # Prevents HP from going negative
        print(f"{self.name} attacks {target.name} for {damage} damage! ({target.name} HP: {target.hp}/{target.max_hp})")

    def is_alive(self) -> bool:
        return self.hp > 0

class Hero(Character):
    def heal(self, amount: int):
        self.hp = min(self.max_hp, self.hp + amount)  # Prevents over-healing
        print(f"{self.name} heals for {amount} HP! (Current HP: {self.hp}/{self.max_hp})")


class Enemy(Character):
    def __init__(self, name: str, max_hp: int, strength: int, loot: Weapon = None):
        # super() calls the parent Character's __init__ method
        super().__init__(name, max_hp, strength)
        self.loot = loot





def battle(hero: Hero, enemy: Enemy):
    print(f"\n--- A wild {enemy.name} appears! ---")
    if enemy.weapon:
        print(f"It is wielding a {enemy.weapon}.")

    while hero.is_alive() and enemy.is_alive():
        print(f"\n{hero.name}: {hero.hp}/{hero.max_hp} HP | {enemy.name}: {enemy.hp}/{enemy.max_hp} HP")
        action = input("Choose action - [A]ttack or [H]eal: ").strip().lower()

        if action == "a":
            hero.attack(enemy)
        elif action == "h":
            hero.heal(15)
        else:
            print("Invalid input! You hesitated and lost your turn.")

        # Enemy's turn (only if it survived the hero's attack)
        if enemy.is_alive():
            enemy.attack(hero)

    # Post-battle resolution
    if hero.is_alive():
        print(f"\nVictory! {hero.name} defeated {enemy.name}!")
        if enemy.loot:
            print(f"{enemy.name} dropped: {enemy.loot}")
            choice = input("Do you want to equip it? [Y/N]: ").strip().lower()
            if choice == "y":
                hero.equip(enemy.loot)
    else:
        print(f"\nDefeat... {hero.name} has fallen.")


if __name__ == "__main__":
    # 1. Create Weapons
    rusty_sword = Weapon("Rusty Sword", damage_bonus=3)
    goblin_dagger = Weapon("Jagged Dagger", damage_bonus=5)
    greatsword = Weapon("Dragon Slayer", damage_bonus=12)

    # 2. Create Hero & equip starting gear
    player = Hero(name="Arthur", max_hp=50, strength=5)
    player.equip(rusty_sword)

    # 3. Create Enemies (some holding weapons, some carrying loot)
    goblin = Enemy(name="Goblin", max_hp=25, strength=3, loot=goblin_dagger)
    goblin.equip(goblin_dagger)  # Enemy uses the weapon it will later drop!

    orc = Enemy(name="Orc Warlord", max_hp=60, strength=8, loot=greatsword)

    # 4. Run the game
    enemies = [goblin, orc]
    for enemy in enemies:
        battle(player, enemy)
        if not player.is_alive():
            break