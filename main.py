from fight import calculate_hit
from read_from_file import read_data


hero = read_data(r"data\heroes.txt")
villain = read_data (r"data\villains.txt")

hero_weapon = read_data(r"data\weapons.txt")
villain_weapon = read_data(r"data\weapons.txt")

hero_hit = calculate_hit(hero, hero_weapon)
villain_hit = calculate_hit(villain, villain_weapon )

print(f"{"hero"} uses {"hero_weapon"} and hits with power {hero_hit}. ")
print(f"{"villain"} uses {"villain_weapon"} and hits with power {villain_hit}. ")

if hero_hit > villain_hit:
    print(f"{hero} save the day !")
elif villain_hit > hero_hit:
    print(f"{villain} adn the dark sides wins !")
else: ("It is a tie !")
