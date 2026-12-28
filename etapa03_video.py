# Chapter 3

# Exercício 1
# def area_of_circle(radius):
#     pi = 3.14
#     area = pi * radius * radius
#     return area

# sword_lenght = 1.0
# spear_lenght = 2.0

# sword_area = area_of_circle(sword_lenght)
# spear_area = area_of_circle(spear_lenght)

# print("Sword lenght:", sword_lenght, "meters.")
# print("Sword attack area:", sword_area, "square meters.")
# print("Spear lenght:", spear_lenght)
# print("Spear attack area:", spear_area, "square meters.")

# Exercício 2
# damage_one = 2
# damage_two = 4
# damage_three = 3
# damage_four = -1
# damage_five = 10
# damage_six = 5

# def triple_attack(slash_one, slash_two, slash_three):
#     total_dmg = slash_one + slash_two + slash_three

#     return total_dmg

# print("Getting damage for", damage_one, damage_two, "and", damage_three, "...")
# print(triple_attack(damage_one, damage_two, damage_three), "points of damage dealt!")
# print("=====================================")

# print("Getting damage for", damage_four, damage_five, "and", damage_six, "...")
# print(triple_attack(damage_four, damage_five, damage_six), "points of damage dealt!")
# print("=====================================")

# Exercício 3
# def main():
#     print("Fantasy Quest is booting up...")
#     print("Game is running")

# main()

# Exercício 4
# def to_celsius(f):
#     celsius = (5 / 9) * (f - 32)
#     return celsius

# def test(f):
#     c = round(to_celsius(f), 2)
#     print(f, "degrees fahrenheit is", c, "degrees celsius")

# test(100)
# test(88)
# test(104)
# test(112)

# Exercício 5
# def hours_to_second(hours):
#     minutes = hours * 60
#     seconds = minutes * 60

#     return seconds

# def test(hours):
#     secs = hours_to_second(hours)
#     print(hours, "hours is", secs, "seconds")

# test(10)
# test(1)
# test(25)
# test(100)
# test(33)

# Exercício 6
# def become_warrior(first_name, last_name, power):
#     title = f"{first_name} {last_name} the warrior"
#     new_power = power + 1

#     return title, new_power

# def main():
#     test("Frodo", "Baggins", 5)
#     test("Bilbo", "Baggins", 10)
#     test("Gandalf", "The Grey", 9000)


# def test(first_name, last_name, power):
#     title, new_power = become_warrior(first_name, last_name, power)
#     print(title, "has a power level of:", new_power)

# main()

# Exercício 7
# def get_punched(health, armor = 0):
#     new_health = health + armor
#     dmg = 50
#     return new_health - dmg

# def get_slashed(health, armor = 0):
#     new_health = health + armor
#     dmg = 100
#     return new_health - dmg

# def test(health, armor):
#     print(f"Health: {health}, Armor: {armor}")
#     print(f"Health after punch: {get_punched(health, armor)}")
#     print("=====================================")
#     print(f"Health: {health}, Armor: {armor}")
#     print(f"Health after slash: {get_slashed(health, armor)}\n")
#     print("=====================================")
#     print(f"Health: {health}, Armor: no armor!")
#     print(f"Health after slash: {get_slashed(health)}\n")
#     print("=====================================")
#     print(f"Health: {health}, Armor: no armor!")
#     print(f"Health after punch: {get_punched(health)}")
#     print("=====================================")

# Exercício 8
# def get_title(first_name, last_name, job):
#     title = first_name + " " + last_name + " the " + job
#     return title

# def test(first_name, last_name, job):
#     title = get_title(first_name, last_name, job)
#     print("First name:", first_name)
#     print("Last name:", last_name)
#     print("Job:", job)
#     print("Title:", title)
#     print("=====================================")


# test("Frodo", "Baggins", "warrior")
# test("Bilbo", "Baggins", "thief")
# test("Gandalf", "The Grey", "wizard")
# test("Aragorn", "Son of Arathorn", "ranger")

# Chapter 4

# Exercício 1
# def get_max_health(modifier, level):
#     return modifier * level

# my_modifier = 5
# my_level = 10

# max_health = get_max_health(my_modifier, my_level)

# print(f"max_health is: {max_health}")

# Exercício 2
# player_level = 4

# def calculate_health(modifier):
#     return player_level * modifier

# def calculate_primary_stats(armor_bonus, modifier):
#     return armor_bonus + modifier + player_level

# print(f"Character has {calculate_health(10)} max health.")

# print(f"Character has {calculate_primary_stats(3, 8)} primary stats.")