from enum import IntEnum
from dataclasses import dataclass
from typing import List
import math

# Enums
class Type(IntEnum):
    NORMAL = 0
    FIRE = 1
    WATER = 2
    ELECTRIC = 3
    GRASS = 4
    ICE = 5
    FIGHTING = 6
    POISON = 7
    GROUND = 8
    FLYING = 9
    PSYCHIC = 10
    BUG = 11
    ROCK = 12
    GHOST = 13
    DRAGON = 14
    DARK = 15
    STEEL = 16
    FAIRY = 17
    TYPE_COUNT = 18

class Category(IntEnum):
    PHYSICAL = 0
    SPECIAL = 1
    STATUS = 2

# Type effectiveness chart
TYPE_CHART = [
    # DEFENDER →
    # NOR FIR WAT ELE GRA ICE FIG POI GRO FLY PSY BUG ROC GHO DRA DAR STE FAI
    [1,1,1,1,1,1,1,1,1,1,1,1,0.5,0,1,1,0.5,1],  # NORMAL
    [1,0.5,0.5,1,2,2,1,1,1,1,1,2,0.5,1,0.5,1,2,1],  # FIRE
    [1,2,0.5,1,0.5,1,1,1,2,1,1,1,2,1,0.5,1,1,1],  # WATER
    [1,1,2,0.5,0.5,1,1,1,0,2,1,1,1,1,0.5,1,1,1],  # ELECTRIC
    [1,0.5,2,1,0.5,1,1,0.5,2,0.5,1,0.5,2,1,0.5,1,0.5,1],  # GRASS
    [1,0.5,0.5,1,2,0.5,1,1,2,2,1,1,1,1,2,1,0.5,1],  # ICE
    [2,1,1,1,1,2,1,0.5,1,0.5,0.5,0.5,2,0,1,2,2,0.5],  # FIGHTING
    [1,1,1,1,2,1,1,0.5,0.5,1,1,1,0.5,0.5,1,1,0,2],  # POISON
    [1,2,1,2,0.5,1,1,2,1,0,1,0.5,2,1,1,1,2,1],  # GROUND
    [1,1,1,0.5,2,1,2,1,1,1,1,2,0.5,1,1,1,0.5,1],  # FLYING
    [1,1,1,1,1,1,2,2,1,1,0.5,1,1,1,1,0,0.5,1],  # PSYCHIC
    [1,0.5,1,1,2,1,0.5,0.5,1,0.5,2,1,1,0.5,1,2,0.5,0.5],  # BUG
    [1,2,1,1,1,2,0.5,1,0.5,2,1,2,1,1,1,1,0.5,1],  # ROCK
    [0,1,1,1,1,1,1,1,1,1,2,1,1,2,1,0.5,1,1],  # GHOST
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,0.5,0],  # DRAGON
    [1,1,1,1,1,1,0.5,1,1,1,2,1,1,2,1,0.5,1,0.5],  # DARK
    [1,0.5,0.5,0.5,1,2,1,1,1,1,1,1,2,1,1,1,0.5,2],  # STEEL
    [1,0.5,1,1,1,1,2,0.5,1,1,1,1,1,1,2,2,0.5,1]  # FAIRY
]

def get_effectiveness(atk: Type, defense: Type) -> float:
    return TYPE_CHART[int(atk)][int(defense)]

# Move class
class Move:
    def __init__(self, name: str, move_type: Type, category: Category, power: int, pp: int):
        self.name = name
        self.type = move_type
        self.category = category
        self.power = power
        self.pp = pp

# Create all moves
Recover = Move("Recover", Type.NORMAL, Category.STATUS, 0, 10)
BodySlam = Move("Body Slam", Type.NORMAL, Category.PHYSICAL, 85, 15)
Boomburst = Move("Boomburst", Type.NORMAL, Category.SPECIAL, 140, 10)
FirePunch = Move("Fire Punch", Type.FIRE, Category.PHYSICAL, 75, 15)
Flamethrower = Move("Flamethrower", Type.FIRE, Category.SPECIAL, 90, 15)
Liquidation = Move("Liquidation", Type.WATER, Category.PHYSICAL, 85, 10)
HydroPump = Move("Hydro Pump", Type.WATER, Category.SPECIAL, 110, 5)
ThunderPunch = Move("Thunder Punch", Type.ELECTRIC, Category.PHYSICAL, 75, 15)
Thunderbolt = Move("Thunderbolt", Type.ELECTRIC, Category.SPECIAL, 90, 15)
LeafBlade = Move("Leaf Blade", Type.GRASS, Category.PHYSICAL, 90, 15)
EnergyBall = Move("Energy Ball", Type.GRASS, Category.SPECIAL, 90, 10)
IcePunch = Move("Ice Punch", Type.ICE, Category.PHYSICAL, 75, 15)
IceBeam = Move("Ice Beam", Type.ICE, Category.SPECIAL, 90, 10)
CloseCombat = Move("Close Combat", Type.FIGHTING, Category.PHYSICAL, 120, 5)
AuraSphere = Move("Aura Sphere", Type.FIGHTING, Category.SPECIAL, 80, 20)
PoisonJab = Move("Poison Jab", Type.POISON, Category.PHYSICAL, 80, 20)
SludgeBomb = Move("Sludge Bomb", Type.POISON, Category.SPECIAL, 90, 10)
Earthquake = Move("Earthquake", Type.GROUND, Category.PHYSICAL, 100, 10)
MudSlap = Move("Mud-Slap", Type.GROUND, Category.SPECIAL, 20, 10)
DrillPeck = Move("Drill Peck", Type.FLYING, Category.PHYSICAL, 80, 10)
Hurricane = Move("Hurricane", Type.FLYING, Category.SPECIAL, 110, 10)
PsychicMove = Move("Psychic", Type.PSYCHIC, Category.SPECIAL, 90, 10)
Psystrike = Move("Psystrike", Type.PSYCHIC, Category.SPECIAL, 100, 5)
Megahorn = Move("Megahorn", Type.BUG, Category.PHYSICAL, 120, 5)
BugBuzz = Move("Bug Buzz", Type.BUG, Category.SPECIAL, 90, 10)
RockSlide = Move("Rock Slide", Type.ROCK, Category.PHYSICAL, 75, 10)
AncientPower = Move("Ancient Power", Type.ROCK, Category.SPECIAL, 60, 5)
ShadowClaw = Move("Shadow Claw", Type.GHOST, Category.PHYSICAL, 70, 15)
ShadowBall = Move("Shadow Ball", Type.GHOST, Category.SPECIAL, 80, 15)
DragonClaw = Move("Dragon Claw", Type.DRAGON, Category.PHYSICAL, 80, 15)
DracoMeteor = Move("Draco Meteor", Type.DRAGON, Category.SPECIAL, 130, 5)
Crunch = Move("Crunch", Type.DARK, Category.PHYSICAL, 80, 15)
DarkPulse = Move("Dark Pulse", Type.DARK, Category.SPECIAL, 80, 15)
MetalClaw = Move("Metal Claw", Type.STEEL, Category.PHYSICAL, 50, 35)
IronHead = Move("Iron Head", Type.STEEL, Category.PHYSICAL, 80, 15)
PlayRough = Move("Play Rough", Type.FAIRY, Category.PHYSICAL, 90, 10)
DazzlingGleam = Move("Dazzling Gleam", Type.FAIRY, Category.SPECIAL, 80, 10)

# Pokemon class
class Pokemon:
    def __init__(self, name: str, types: List[Type], hp: int, attack: int, defense: int,
                 sp_attack: int, sp_defense: int, speed: int, moves: List[Move]):
        self.name = name
        self.types = types
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.moves = moves

def calculate_damage(attacker: Pokemon, defender: Pokemon, move: Move) -> int:
    if move.category == Category.STATUS:
        return 0

    atk_stat = attacker.attack if move.category == Category.PHYSICAL else attacker.sp_attack
    def_stat = defender.defense if move.category == Category.PHYSICAL else defender.sp_defense
    
    effectiveness = 1.0
    for t in defender.types:
        effectiveness *= get_effectiveness(move.type, t)

    stab = 1.0
    for t in attacker.types:
        if t == move.type:
            stab = 1.5
            break

    damage = (((22.0 * move.power * (atk_stat / def_stat)) / 50.0) + 2.0) * stab * effectiveness
    percent = (damage / defender.hp) * 100.0
    rounded = max(10, math.ceil(percent / 10.0) * 10)

    return int(rounded)

# State class
class State:
    def __init__(self, p1: Pokemon, p2: Pokemon, hp1: int = 100, hp2: int = 100, 
                pp1=None , pp2=None):
        self.p1 = p1
        self.p2 = p2
        self.hp1 = hp1
        self.hp2 = hp2
        
        if pp1 is None:
            self.pp1 = []
            for move in self.p1.moves:
                self.pp1.append(move.pp)
        else:
            self.pp1 = pp1
    
        if pp2 is None:
            self.pp2 = []
            for move in self.p2.moves:
                self.pp2.append(move.pp)
        else:
            self.pp2 = pp2

    def __hash__(self):
        return hash((
            self.p1.name,
            self.hp1,
            tuple(self.pp1),
            self.p2.name,
            self.hp2,
            tuple(self.pp2)
        ))

    def __eq__(self, other):
        return (
            self.p1.name == other.p1.name and
            self.hp1 == other.hp1 and
            self.pp1 == other.pp1 and
            self.p2.name == other.p2.name and
            self.hp2 == other.hp2 and
            self.pp2 == other.pp2
        )


    def identity(self) -> str:
        return f"{self.p1.name}_{self.hp1}_{self.p2.name}_{self.hp2}"

    def apply_move(self, attacker: Pokemon, defender: Pokemon, attacker_hp: int,
                   defender_hp: int, move: Move) -> tuple:
        if attacker_hp <= 0 or defender_hp <= 0:
            return attacker_hp, defender_hp

        damage = calculate_damage(attacker, defender, move)
        defender_hp = max(0, defender_hp - damage)
        return attacker_hp, defender_hp

    def apply_recover(self, attacker_hp: int, defender_hp: int) -> tuple:
        if attacker_hp <= 0 or defender_hp <= 0:
            return attacker_hp, defender_hp

        attacker_hp = min(100, attacker_hp + 50)
        return attacker_hp, defender_hp

    def step(self, move_index1: int, move_index2: int) -> 'State':
        
        
        
        next_state = State(self.p1, self.p2, self.hp1, self.hp2, self.pp1.copy(), self.pp2.copy())


        if next_state.pp1[move_index1] <=0:
            return None
        if next_state.pp2[move_index2] <=0:
            return None

        next_state.pp1[move_index1] -= 1
        next_state.pp2[move_index2] -= 1
        move1 = self.p1.moves[move_index1]
        move2 = self.p2.moves[move_index2]

        p1_first = self.p1.speed >= self.p2.speed

        if p1_first:
            if move1.name == "Recover":
                next_state.hp1, next_state.hp2 = next_state.apply_recover(next_state.hp1, next_state.hp2)
            else:
                next_state.hp1, next_state.hp2 = next_state.apply_move(self.p1, self.p2, next_state.hp1, next_state.hp2, move1)

            if move2.name == "Recover":
                next_state.hp2, next_state.hp1 = next_state.apply_recover(next_state.hp2, next_state.hp1)
            else:
                next_state.hp2, next_state.hp1 = next_state.apply_move(self.p2, self.p1, next_state.hp2, next_state.hp1, move2)
        else:
            if move2.name == "Recover":
                next_state.hp2, next_state.hp1 = next_state.apply_recover(next_state.hp2, next_state.hp1)
            else:
                next_state.hp2, next_state.hp1 = next_state.apply_move(self.p2, self.p1, next_state.hp2, next_state.hp1, move2)

            if move1.name == "Recover":
                next_state.hp1, next_state.hp2 = next_state.apply_recover(next_state.hp1, next_state.hp2)
            else:
                next_state.hp1, next_state.hp2 = next_state.apply_move(self.p1, self.p2, next_state.hp1, next_state.hp2, move1)

        return next_state
    

class pokebattle:
    def __init__(self):
        self.graph = {}
        self.visited = set()
        self.queue = []
    
    def construct_graph(self, initial_state):
        self.queue.append(initial_state)
        self.visited.add(initial_state)

        while self.queue:
            current_state = self.queue.pop(0)
            self.graph[current_state] = []
            for i in range(len(current_state.p1.moves)):
                    for j in range(len(current_state.p2.moves)):                       
                        next_state = current_state.step(i,j)
                        if next_state is not None:
                            self.graph[current_state].append(next_state)
                            if next_state not in self.visited:
                                self.visited.add(next_state)
                                self.queue.append(next_state)


def main():
    team1 = [
        Pokemon("Charizard", [Type.FIRE, Type.FLYING], 78, 84, 78, 109, 85, 100, [Flamethrower, Hurricane, ShadowBall, Recover]),
        Pokemon("Feraligatr", [Type.WATER], 85, 105, 100, 79, 83, 78, [Liquidation, IcePunch, Crunch, Earthquake]),
        Pokemon("Scizor", [Type.BUG, Type.STEEL], 70, 130, 100, 55, 80, 65, [IronHead, MetalClaw, BugBuzz, Recover]),
        Pokemon("Decidueye", [Type.GRASS, Type.GHOST], 78, 107, 75, 100, 100, 70, [LeafBlade, ShadowClaw, EnergyBall, Recover]),
        Pokemon("Garchomp", [Type.DRAGON, Type.GROUND], 108, 130, 95, 80, 85, 102, [Earthquake, DragonClaw, Crunch, FirePunch]),
        Pokemon("Reuniclus", [Type.PSYCHIC], 110, 65, 75, 125, 85, 30, [PsychicMove, Psystrike, ShadowBall, Recover])
    ]

    team2 = [
        Pokemon("Blastoise", [Type.WATER], 79, 83, 100, 85, 105, 78, [HydroPump, IceBeam, AuraSphere, Recover]),
        Pokemon("Blaziken", [Type.FIRE, Type.FIGHTING], 80, 120, 70, 110, 70, 80, [Flamethrower, CloseCombat, FirePunch, ThunderPunch]),
        Pokemon("Chesnaught", [Type.GRASS, Type.FIGHTING], 88, 107, 122, 74, 75, 64, [LeafBlade, CloseCombat, Earthquake, Recover]),
        Pokemon("Tyranitar", [Type.ROCK, Type.DARK], 100, 134, 110, 95, 100, 61, [Crunch, RockSlide, Earthquake, IcePunch]),
        Pokemon("Gengar", [Type.GHOST, Type.POISON], 60, 65, 60, 130, 75, 110, [ShadowBall, SludgeBomb, Thunderbolt, Recover]),
        Pokemon("Alakazam", [Type.PSYCHIC], 55, 50, 45, 135, 95, 120, [PsychicMove, Psystrike, ShadowBall, Recover])
    ]

if __name__ == "__main__":
    main()
