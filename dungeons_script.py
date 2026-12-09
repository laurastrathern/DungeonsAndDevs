from abc import ABC, abstractmethod
from enum import Enum
import random
import time
import emoji
from prettytable import prettytable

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



class Java_Developer(Developer):
    pass

class IRD_Developer(Developer):
    pass

class AVS_Developer(Developer):
    pass

class Dialogue_Flow_Developer(Developer):
    pass