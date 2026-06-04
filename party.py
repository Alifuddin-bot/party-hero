class Hero:
    def __init__(self, name, job, hp, hero_type="hero"):
        self.name = name
        self.job = job
        self.hp = hp
        self.max_hp = hp
        self.type = hero_type
        self.rage_mode = False

        print(f"✨ {self.name} memasuki arena!")

    def is_alive(self):
        return self.hp > 0

    def attack(self, enemy, damage):
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati dan tidak bisa menyerang!")
            return

        if damage <= 0:
            print("❌ Damage harus lebih dari 0!")
            return

        # Boss Rage Mode
        if (
            self.type == "boss"
            and self.hp <= self.max_hp / 2
            and not self.rage_mode
        ):
            self.rage_mode = True
            print("😈 Raja Iblis memasuki RAGE MODE!")

        # Critical Hit saat Rage Mode
        if self.type == "boss" and self.rage_mode:
            damage *= 2
            print(f"💥 CRITICAL HIT! {self.name} menyerang lebih kuat!")

        print(f"⚔️ {self.name} menyerang {enemy.name} sebesar {damage} damage!")
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.hp -= damage

        if self.hp < 0:
            self.hp = 0

        print(f"❤️ {self.name} sekarang memiliki HP {self.hp}")

        if self.hp == 0:
            print(f"💀 {self.name} telah mati!")

    def heal(self):
        if not self.is_alive():
            print(f"❌ {self.name} sudah mati dan tidak bisa heal!")
            return

        if self.job == "Warrior":
            heal_amount = 15

        elif self.job == "Mage":
            heal_amount = 20

        elif self.job == "Healer":
            heal_amount = 40

        else:
            heal_amount = 10

        self.hp += heal_amount

        if self.hp > self.max_hp:
            self.hp = self.max_hp

        print(f"💚 {self.name} heal {heal_amount} HP")
        print(f"❤️ HP sekarang: {self.hp}")


# ======================
# PARTY HERO
# ======================

warrior = Hero("Zilong", "Warrior", 120)
mage = Hero("Eudora", "Mage", 80)
healer = Hero("Rafaela", "Healer", 90)

# ======================
# MUSUH
# ======================

goblin = Hero("Goblin", "Monster", 60, "normal")
boss = Hero("Raja Iblis", "Boss", 200, "boss")

print("\n===== BATTLE 1 : PARTY VS GOBLIN =====")

warrior.attack(goblin, 30)
mage.attack(goblin, 40)

print("\nGoblin mencoba menyerang...")
goblin.attack(warrior, 20)

warrior.attack(goblin, 50)

print("\n===== BATTLE 2 : PARTY VS RAJA IBLIS =====")

mage.attack(boss, 60)
warrior.attack(boss, 50)

print("\nHealer membantu tim...")
healer.heal()

warrior.attack(boss, 10)

print("\nRaja Iblis mulai marah...")
boss.attack(warrior, 25)

print("\nSerangan terakhir...")
mage.attack(boss, 100)