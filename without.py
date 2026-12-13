import random

heroes = ["Thunder", "Blaze", "Storm"]
villains = ["Shadow", "Venom King", "Darkness"]

hero = random.choice(heroes)
villain = random.choice(villains)

hero_power = random.randint(1, 100)
villain_power = random.randint(1, 100)

print("Epic Fight!")
print(hero, "vs", villain)
print(hero, "attack power:", hero_power)
print(villain, "attack power:", villain_power)

if hero_power > villain_power:
    print(hero, "wins!")
elif villain_power > hero_power:
    print(villain, "wins!")
else:
    print("It's a tie!")