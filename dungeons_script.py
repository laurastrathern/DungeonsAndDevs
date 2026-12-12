from abc import ABC, abstractmethod
from enum import Enum
import random
import time
import emoji
from prettytable import prettytable
from smack_talk import smack_talk_dictionary

class SkillType(Enum):
    JAVA = 'java'
    IRD = 'ird'
    AVS = 'avs'
    DF = 'dialogue_flow'

class Die:
    def __init__(self, sides) -> None:
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

class Tech_Tool:
    #more recent versions are harder to hack
    def __init__(self, name, version, description, hack_die, debug_die, skill_type) -> None:
        self.name = name
        self.version = version
        self.description = description
        self.hack_die = hack_die
        self.debug_die = debug_die
        self.skill_type = skill_type

class Developer(ABC):
    dice_dictionary = {
        'd4': Die(4),
        'd6': Die(6),
        'd8': Die(8),
        'd10': Die(10),
        'd12': Die(12),
        'd20': Die(20)
    }

    def __init__(self, name, role, java_skill, ird_skill, avs_skill, dialogue_flow_skill, experience, unit_tests, tool_list) -> None:
        self.name = name
        self.role = role

        self.skill_dictionary = {
            SkillType.JAVA.value: java_skill,
            SkillType.IRD.value: ird_skill,
            SkillType.AVS.value: avs_skill,
            SkillType.DF.value: dialogue_flow_skill
        }
        
        self.experience = experience
        self.unit_tests = unit_tests
        self.tool_list = tool_list
        self.is_hacked = False
        self.locked_out = False
        self.on_fire = False
        self.emotional_damage = 0
        self.cyber_security_calls = 0
        self.damage_incurred = 0

    def hack(self, target, tool: Tech_Tool):
        print(f"{self.name} is hacking {target.name}!")

        skilled_bonus = self.skill_dictionary.get(tool.skill_type)
        attack_roll = self.dice_dictionary.get('d20').roll()
        total_attack = attack_roll + skilled_bonus
        time.sleep(3)
        print(f"Attack Roll: {attack_roll} + Skill Bonus: {skilled_bonus} = Total Attack: {total_attack}")
        time.sleep(2)
        is_critical_success = attack_roll == 20
        is_critical_failure = attack_roll == 1

        target_defence = target.unit_tests
        if target.emotional_damage > 0:
            print(f"{target.name} is still crying over your sick burn, and is slower to defend themselves!")
            time.sleep(2)
            target_defence -= 1
            if target.emotional_damage > 3:
                target_defence -= 1

        if total_attack >= target_defence or is_critical_success:
            print(f"Attack successful! {target.name} has been hacked.")
            target.is_hacked = True
            damage_roll = tool.hack_die.roll()

            if is_critical_success:
                print(f"Critical hit! Damage roll of {damage_roll} is doubled!")
                damage_roll *= 2

            print(f"Damage Roll with {tool.name}: {damage_roll}")
            target.take_hacking_damage(damage_roll)
        else:
            if is_critical_failure:
                print(f"Critical failure! {self.name} forogt to use a VPN and their location has been traced!")
                time.sleep(1)
                print(f"{target.name} has the opportunity to counter-hack!")
            else:
                print(f"Awkwaard! {self.name} hit a firewall and their attack was blocked.")

        return total_attack


    def smack_talk(self, target: 'Developer'):
        print(f"{self.name} is smack talking {target.name}!")
        smack_talk_roll = self.dice_dictionary.get('d20').roll()
        time.sleep(3)
        print(f"Smack Talk Roll = {smack_talk_roll}")
        time.sleep(2)

        is_critical_success = smack_talk_roll == 20
        is_critical_failure = smack_talk_roll == 1

        smack_talk_text = ""

        for dictionary_entry in smack_talk_dictionary.values():
            if smack_talk_roll in dictionary_entry.get("roll"):
                smack_text_list = dictionary_entry.get("smack")
                smack_ref = random.randint(0, len(smack_text_list) -1)
                smack_talk_text = smack_text_list[smack_ref]
                print(f"{self.name} says to {target.name}: {smack_talk_text}")

        if smack_talk_roll >= 14:
            if is_critical_success:
                target.emotional_damage += 3
            else:
                target.emotional_damage += 2
            print(f"Ooh burn! {target.name} suffers emotional damage and is easier to hack for the next {target.emotional_damage} turns!")
        else:
            if is_critical_failure:
                self.emotional_damage += 1
                print(f"{self.name} failed to talk smack and has embarressed themselves. They suffer humiliating emptional damage for the next {self.emotional_damage} turns!")

    def debug(self, tool: Tech_Tool):
        print(f"{self.name} is debugging the code!")
        time.sleep(3)

        if self.damage_incurred == 0:
            print(f"There are no known bugs in the system so this was an interesting choice. {self.name} is most likely procrastinating.")
            time.sleep(1)
            print("Nothing happens.")

        else:
            debug_roll = self.dice_dictionary.get('d20').roll()
            debug_boost = self.skill_dictionary.get(tool.skill_type)
            debug_total = debug_roll + debug_boost
            print(f"Debug Roll: {debug_roll} + Skill Bonus: {debug_boost} = Total Debug: {debug_total}")
            time.sleep(2)


    def call_cyber_security(self, target: 'Developer', game):
        time.sleep(2)
        print(f"{self.name} is calling Cyber Security for help!")
        time.sleep(3)


    def run_test(self):
        print(f"{self.name} is running unit tests!")


    def counter_hack(self, target):
        print(f"{self.name} is counter-hacking {target.name}!")


    def take_hacking_damage(self, damage):
        time.sleep(1)
        print(f"{self.name} is taking {damage} hacking damage!")
        print(emoji.emojize(":face_with_head_bandage:"))
        time.sleep(1)

        if damage >= self.experience / 2 and not self.is_hacked:
            print(f"{self.name} is severely hacked and needs to reboot their system!")
            self.is_hacked = True

        self.experience -= damage
        self.damage_incurred += damage
        if self.experience <= 0:
            print(f"{self.name} has been locked out of their system and needs to call cybersecurity to regain access!")
            self.locked_out = True
            self.experience = 0

        time.sleep(1)
        print(f"{self.name} has {self.experience} experience points remaining.")


    def quit(self, game):
        print(f"{self.name} is quitting the game!")


    action_dictionary = {
        1: {
            "function": hack,
            "description": "Attempt to hack a target.",
            "requires_target": True,
            "requires_tool": True
        },
        2: {
            "function": smack_talk,
            "description": "Attempt to smack talk a target.",
            "requires_target": True
        },
        3: {
            "function": debug
        },
        4: {
            "function": run_test
    
        },
        5: {
            "function": quit,
            "description": "Quit the game.",
            "requires_game": True
        }
    }

    locked_out_action_dictionary = {
                1: {
            "function": call_cyber_security,
            "description": "Call cyber security for help.",
            "requires_target": True,
            "requires_game": True
        },
        2: {
            "function": quit,
            "description": "Quit the game.",
            "requires_game": True
        }
    }


    reaction_dictionary = {
        1: counter_hack
    }



class Java_Developer(Developer):
    pass

class IRD_Developer(Developer):
    pass

class AVS_Developer(Developer):
    pass

class Dialogue_Flow_Developer(Developer):
    pass


class Game: 
    def __init__(self):
        self.player_dev: Developer = None
        self.enemy_dev: Developer = None
        self.dev_list = []

        self.tool_list = [
            Tech_Tool("Postman", "v10.0", "API testing tool", Die(8), Die(8), SkillType.IRD.value),
            Tech_Tool("IntelliJ", "v10.0", "API testing tool", Die(10), Die(12), SkillType.IRD.value),
            Tech_Tool("Visual Studio Code", "v10.0", "API testing tool", Die(12), Die(10), SkillType.IRD.value),
            Tech_Tool("Composer", "v10.0", "API testing tool", Die(8), Die(4), SkillType.IRD.value),
            Tech_Tool("Dialogue Flow", "v10.0", "API testing tool", Die(6), Die(8), SkillType.IRD.value),
        ]

        self.character_list = [
            Java_Developer("Laura", "Java Developer", 5, 2, 2, 1, 15, 15, [self.tool_list[0], self.tool_list[1]]),
            AVS_Developer("Steven", "AVS Developer", 2, 2, 5, 1, 16, 14, [self.tool_list[2], self.tool_list[3]])
        ]


    def start_new_game(self):
        print(emoji.emojize(":crossed_swords: Welcome to Dungeons and Devs! :crossed_swords:"))
        time.sleep(1)
        print("Choose your fighter:")
        for index, character in enumerate(self.character_list):
            time.sleep(1)
            print(f"Press {index + 1} to choose {character.name}, a {character.role} with {character.expereince} experience points.")
        time.sleep(1)
        user_choice = int(input("Enter your choice:" )) - 1
        if 0 <= user_choice < len(self.character_list):
            self.player_dev = self.character_list[user_choice]
            print(f"")


    def end_game(self):
        time.sleep(2)
        if self.player_dev.on_fire and self.enemy_dev.on_fire:
            print("Both developers have caught on fire! It's a draw!")
        elif self.player_dev.on_fire:
            print("You have been caught in a fire. Game over.")
        elif self.enemy_dev.on_fire:
            print("Your enemy has been caught in a fire. You win!")
        else:
            print("No one has been caught in a fire. Oh well.")

        print("Goodbye game")
        play_again = int(input("Would you like to play again? (1 for yes, 2 for no): ")) == 1
        if play_again:
            self.start_new_game()
        else:
            print("Thanks for playing!")
            self.player_dev = None
            self.enemy_dev = None



#Main execution script
new_game = Game()
new_game.start_new_game()