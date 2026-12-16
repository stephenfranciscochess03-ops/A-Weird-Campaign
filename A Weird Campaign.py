import time
import random
class Character:
    def __init__(self, name, health, strength, speed, defense):
        self.name = name
        self.health = health
        self.strength = strength
        self.speed = speed
        self.defense = defense

    def attack(self, target):
        if target.defense == 0:
            damage = self.strength
            print(f'{self.name} has dealt {damage} damage to {target.name}')
            target.health -= damage
        else:
            damage =self.strength - max(0, target.defense + random.randint(-2, 2))
            target.health -= damage
            print(f'{self.name} has dealt {damage} damage to {target.name}')

    def heal(self):
        global healing_potion
        if healing_potion >= 0:
            player.health = min(100, player.health + 15)
            print(f'{self.name} has used a healing potion!')
            print(f'Healed 15 health. {healing_potion} healing potion left')
        else:
            print('Out of Healing Potion')


def Encounter(player, Attacker):
    print(f"You have encountered a {Attacker.name}!")
    Health_check(player, Attacker)

def Health_check(Player, Attacker):
    if Player.health >= 0:
        print(f'{Player.name} has {Player.health} health')
    if Attacker.health >= 0:
        print(f'{Attacker.name} has {Attacker.health} health')


def Action(player, Attacker):
    while True:
            Action = str(input("Choose an Action(Fight, Heal, Run): ")).lower()
            if Action == "fight":
                player.attack(Attacker)
                break
            elif Action == "heal":
                global healing_potion
                if healing_potion > 0:
                    healing_potion -= 1
                    player.heal()
                    break
                else:
                    print("Out of Healing Potion")
            elif Action == "run":
                if player.speed > Attacker.speed:
                    print(f'{player.name} has escaped the battle')
                    return "escaped"
                else:
                    print(f'{player.name} could not escape the {Attacker.name}')
                    return "done"
            else:
                print("Action is not possible")

def battle(player, attacker):
    while True:
        if player.health <= 0:
            print(f'{player.name} has Died!')
            print(f'{attacker.name} has won the battle')
            exit()

        result = Action(player, attacker)
        if result == "escaped":
            break

        if attacker.health <= 0:
            print(f'{attacker.name} has Died!')
            print(f'{player.name} has won the battle')
            break

        attacker.attack(player)
        Health_check(player, attacker)




player = Character('player',100, 20, 30, 5)
Dog = Character("Dog", 45, 15, 80, 0)
Bum = Character("Bum", 40, 20, 25, 7)
Old_Lady = Character("Old Lady", 40, 50, 5, 2)
healing_potion:int = 2

Encounter(player, Dog)
battle(player, Dog)

print(f'You find yourself in the streets there is an {Bum.name} and an {Old_Lady.name}')
while True:
        Choice = input(f"Who do you attack? The {Bum.name} or The {Old_Lady.name}?: ").lower()
        if Choice == "old lady":
            Encounter(player, Old_Lady)
            battle(player, Old_Lady)
            break
        elif Choice == "bum":
            Encounter(player, Bum)
            battle(player, Bum)
            break
        else:
            print(f"Cant rob that ({Bum.name} or {Old_Lady.name})")