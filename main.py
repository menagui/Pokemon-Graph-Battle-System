from enum import IntEnum
from dataclasses import dataclass
from typing import List
import math
import random


#Contador de KOs dos pokemons(performance)
pokemon_ko = {}

# Dicionario de quando um pokemon consegue dar KO no outro mesmo tendo desvantagem de tipo
type_disadvantage_wins = set()

# Dicionario para registrar vitórias
battle_wins = {}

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

# Retorna a efetividade conforme a matriz/lista acima
def get_effectiveness(atk: Type, defense: Type) -> float:
    return TYPE_CHART[int(atk)][int(defense)]

# Move class
class Move:
    def __init__(self, name: str, move_type: Type, category: Category, power: int):
        self.name = name
        self.type = move_type
        self.category = category
        self.power = power

# Create all moves
Recover = Move("Recover", Type.NORMAL, Category.STATUS, 0)
BodySlam = Move("Body Slam", Type.NORMAL, Category.PHYSICAL, 85)
Boomburst = Move("Boomburst", Type.NORMAL, Category.SPECIAL, 140)
FirePunch = Move("Fire Punch", Type.FIRE, Category.PHYSICAL, 75)
Flamethrower = Move("Flamethrower", Type.FIRE, Category.SPECIAL, 90)
Liquidation = Move("Liquidation", Type.WATER, Category.PHYSICAL, 85)
HydroPump = Move("Hydro Pump", Type.WATER, Category.SPECIAL, 110)
ThunderPunch = Move("Thunder Punch", Type.ELECTRIC, Category.PHYSICAL, 75)
Thunderbolt = Move("Thunderbolt", Type.ELECTRIC, Category.SPECIAL, 90)
LeafBlade = Move("Leaf Blade", Type.GRASS, Category.PHYSICAL, 90)
EnergyBall = Move("Energy Ball", Type.GRASS, Category.SPECIAL, 90)
IcePunch = Move("Ice Punch", Type.ICE, Category.PHYSICAL, 75)
IceBeam = Move("Ice Beam", Type.ICE, Category.SPECIAL, 90)
CloseCombat = Move("Close Combat", Type.FIGHTING, Category.PHYSICAL, 120)
AuraSphere = Move("Aura Sphere", Type.FIGHTING, Category.SPECIAL, 80)
PoisonJab = Move("Poison Jab", Type.POISON, Category.PHYSICAL, 80)
SludgeBomb = Move("Sludge Bomb", Type.POISON, Category.SPECIAL, 90)
Earthquake = Move("Earthquake", Type.GROUND, Category.PHYSICAL, 100)
MudSlap = Move("Mud-Slap", Type.GROUND, Category.SPECIAL, 20)
DrillPeck = Move("Drill Peck", Type.FLYING, Category.PHYSICAL, 80)
Hurricane = Move("Hurricane", Type.FLYING, Category.SPECIAL, 110)
PsychicMove = Move("Psychic", Type.PSYCHIC, Category.SPECIAL, 90)
Psystrike = Move("Psystrike", Type.PSYCHIC, Category.SPECIAL, 100)
Megahorn = Move("Megahorn", Type.BUG, Category.PHYSICAL, 120)
BugBuzz = Move("Bug Buzz", Type.BUG, Category.SPECIAL, 90)
RockSlide = Move("Rock Slide", Type.ROCK, Category.PHYSICAL, 75)
AncientPower = Move("Ancient Power", Type.ROCK, Category.SPECIAL, 60)
ShadowClaw = Move("Shadow Claw", Type.GHOST, Category.PHYSICAL, 70)
ShadowBall = Move("Shadow Ball", Type.GHOST, Category.SPECIAL, 80)
DragonClaw = Move("Dragon Claw", Type.DRAGON, Category.PHYSICAL, 80)
DracoMeteor = Move("Draco Meteor", Type.DRAGON, Category.SPECIAL, 130)
Crunch = Move("Crunch", Type.DARK, Category.PHYSICAL, 80)
DarkPulse = Move("Dark Pulse", Type.DARK, Category.SPECIAL, 80)
MetalClaw = Move("Metal Claw", Type.STEEL, Category.PHYSICAL, 50)
IronHead = Move("Iron Head", Type.STEEL, Category.PHYSICAL, 80)
PlayRough = Move("Play Rough", Type.FAIRY, Category.PHYSICAL, 90)
DazzlingGleam = Move("Dazzling Gleam", Type.FAIRY, Category.SPECIAL, 80)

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
    # Caso for um golpe da categoria status (não da dano na nossa simulação), ele nao retorna dano
    if move.category == Category.STATUS:
        return 0

    #Número padrão de ataque de cada Pokemon
    atk_stat = attacker.attack if move.category == Category.PHYSICAL else attacker.sp_attack
    #Número padrão de defesa de cada Pokemon
    def_stat = defender.defense if move.category == Category.PHYSICAL else defender.sp_defense
    
    # Descobre o quão efetivo é tipo do movimento em comparação a lista d tipos do Pokemon atacado
    effectiveness = 1.0
    for t in defender.types:
        effectiveness *= get_effectiveness(move.type, t)

    # Bônus caso o tipo do movimento de ataque for o mesmo do pokemon aque esta atacando
    stab = 1.0
    for t in attacker.types:
        if t == move.type:
            stab = 1.5
            break

    # Fórmula oficial dos jogos pokemons (sem contar fator de potencial golpe crítico, o RNG)
    damage = (((22.0 * move.power * (atk_stat / def_stat)) / 50.0) + 2.0) * stab * effectiveness
    percent = (damage / defender.hp) * 100.0

    # Arredondado para não subir muito o número de possibilidades e estados diferentes
    rounded = max(10, math.ceil(percent / 10.0) * 10)

    return int(rounded)

# State class
class State:
    def __init__(self, team1: List[Pokemon], team2: List[Pokemon], 
                 p1_team_idx: int = 0, p2_team_idx: int = 0,
                 p1_hp_list=None, p2_hp_list=None):
        """
        Estado de uma batalha entre dois times
        
        team1/team2: Lista com todos os 6 Pokémon do time
        p1_team_idx/p2_team_idx: Qual Pokémon está ativo (0-5)
        p1_hp_list/p2_hp_list: HP atual de cada Pokémon do time
        p1_pp_list/p2_pp_list: PP atual de cada movimento de cada Pokémon
        """
        self.team1 = team1
        self.team2 = team2
        
        self.p1_team_idx = p1_team_idx
        self.p2_team_idx = p2_team_idx
        
        # Pokémon que estão em batalha no momento do estado atual
        self.p1 = team1[p1_team_idx] #Pokemon 0 da lista passada no main
        self.p2 = team2[p2_team_idx]
        
        # HP de cada Pokémon do time
        # Faz uma verificação caso seja o primeiro estado, então teria que ter todos os Pokemons do time com 100 de HP
        if p1_hp_list is None:
            self.p1_hp_list = [100] * len(team1)
        else:
            self.p1_hp_list = p1_hp_list
            
        if p2_hp_list is None:
            self.p2_hp_list = [100] * len(team2)
        else:
            self.p2_hp_list = p2_hp_list
        
        # PP de cada Pokémon do time
        #Caso for o primeiro turno, ele percorre todos os pokemons do time, consultando o pp de cada movimento e adicionando na lista que vai ter este comportamento aqui:
        """
        self.p1_pp_list = [
        [15, 10, 10, 15],   # PP dos movimentos do Pokémon 0
        [10, 15, 20, 10],   # PP dos movimentos do Pokémon 1
        [15, 15, 10, 10],   # PP dos movimentos do Pokémon 2
        # ... etc
        ]
        """
        

    # Aqui é usado a função hash nativa do python para armazenar como uma forma de id_único aquele estado que esat sendo analisado, e ele é muito importante para o algoritmo ter rapido acesso a ele em função do visited = []
    def __hash__(self):
        return hash((
            tuple(p.name for p in self.team1),
            self.p1_team_idx,
            tuple(self.p1_hp_list),
            tuple(p.name for p in self.team2),
            self.p2_team_idx,
            tuple(self.p2_hp_list)
        ))
    # O _eq__ serve como função auxiliar porque o hash so serve para criar o código único do estado, mas aquilo que vai comparar os estados é o __eq__
    def __eq__(self, other):
        return (
            self.p1_team_idx == other.p1_team_idx and
            self.p1_hp_list == other.p1_hp_list and
            self.p2_team_idx == other.p2_team_idx and
            self.p2_hp_list == other.p2_hp_list
        )

    # Retorna o pokemon ativo do time 1
    def get_p1_active(self) -> Pokemon:
        return self.team1[self.p1_team_idx]
    
    # Retorna o pokemon ativo do time 2
    def get_p2_active(self) -> Pokemon:
        return self.team2[self.p2_team_idx]
    
    # Retorna o HP atual do pokemon ativo do time 1
    def get_p1_current_hp(self) -> int:
        return self.p1_hp_list[self.p1_team_idx]
    
    # Retorna o HP atual do pokemon ativo do time 2
    def get_p2_current_hp(self) -> int:
        return self.p2_hp_list[self.p2_team_idx]
    
    # Muda o valor do HP do pokemon ativo do time 1
    def set_p1_current_hp(self, hp: int):
        self.p1_hp_list[self.p1_team_idx] = max(0, hp)

    # Muda o valor do HP do pokemon ativo do time 2
    def set_p2_current_hp(self, hp: int):
        self.p2_hp_list[self.p2_team_idx] = max(0, hp)
    
    # Essa função é a base da batalha em times, porque é ela que faz com que o próximo pokemon seja chamado (No algoritmo estamos usando uma lógica simplificada de sempre chamar o proximo pokemon na lista [0], [1], [2], [3], ...)
    def send_next_p1(self) -> bool:
        
        for i in range(self.p1_team_idx + 1, len(self.team1)):
            if self.p1_hp_list[i] > 0:
                self.p1_team_idx = i
                self.p1 = self.team1[i]
                return True
        return False
    
    def send_next_p2(self) -> bool:

        for i in range(self.p2_team_idx + 1, len(self.team2)):
            if self.p2_hp_list[i] > 0:
                self.p2_team_idx = i
                self.p2 = self.team2[i]
                return True
        return False
    
    # Verifica se todo o time esta com o hp igual ou menor que 0
    def is_p1_team_fainted(self) -> bool:
        return all(hp <= 0 for hp in self.p1_hp_list)
    
    def is_p2_team_fainted(self) -> bool:
        return all(hp <= 0 for hp in self.p2_hp_list)

    # Função que cria o próximo turno (ou estado) da batalha
    def step(self, move_index1: int, move_index2: int) -> 'State':
        # Cria novo estado copiando dados
        next_state = State(
            self.team1, self.team2,
            self.p1_team_idx, self.p2_team_idx,
            self.p1_hp_list.copy(),
            self.p2_hp_list.copy()
        )
        
        

        move1 = self.p1.moves[move_index1]
        move2 = self.p2.moves[move_index2]
        
        # Determina quem ataca primeiro (baseado em velocidade)
        p1_first = self.p1.speed >= self.p2.speed
        
        if p1_first:
            # P1 ataca primeiro
            if move1.name == "Recover":
                hp = next_state.get_p1_current_hp()
                hp = min(self.p1.hp, hp + 50)
                next_state.set_p1_current_hp(hp)
            else:
                damage = calculate_damage(self.p1, self.p2, move1)
                old_hp2 = next_state.get_p2_current_hp()
                hp2 = old_hp2 - damage
                next_state.set_p2_current_hp(hp2)
                if old_hp2 > 0 and hp2 <= 0:
                    pokemon_ko[self.p1.name] = (
                        pokemon_ko.get(self.p1.name, 0) + 1
                    )
                    # Contador de Vítória
                    battle_wins[(self.p1.name, self.p2.name)] = (
                        battle_wins.get((self.p1.name, self.p2.name), 0) + 1
                    )

                    # Contador de vezes em que um pokemon conseguiu dar KO no outro mesmo em desvantagem
                    if set(self.p1.types) != set(self.p2.types):
                        effectiveness_dictionary = 1
                        for p1_types in self.p1.types: 
                            for p2_types in self.p2.types:
                                effectiveness_dictionary *= get_effectiveness(
                                    p1_types,
                                    p2_types
                                )

                        if effectiveness_dictionary < 1:
                            type_disadvantage_wins.add(
                                (self.p1.name, self.p2.name)
                            )
                            
            # P2 ataca depois (se ainda estiver vivo)
            if next_state.get_p2_current_hp() > 0:
                if move2.name == "Recover":
                    hp = next_state.get_p2_current_hp()
                    hp = min(self.p2.hp, hp + 50)
                    next_state.set_p2_current_hp(hp)
                else:
                    damage = calculate_damage(self.p2, self.p1, move2)
                    old_hp1 = next_state.get_p1_current_hp()
                    hp1 = old_hp1 - damage
                    next_state.set_p1_current_hp(hp1)
                    if old_hp1 > 0 and hp1 <= 0:
                        pokemon_ko[self.p2.name] = (
                            pokemon_ko.get(self.p2.name, 0) + 1
                        )

                        # Contador de Vítória
                        battle_wins[(self.p2.name, self.p1.name)] = (
                            battle_wins.get((self.p2.name, self.p1.name), 0) + 1
                        )

                        # Contador de vezes em que um pokemon conseguiu dar KO no outro mesmo em desvantagem
                        if set(self.p1.types) != set(self.p2.types):
                            effectiveness_dictionary = 1
                            for p2_types in self.p2.types: 
                                for p1_types in self.p1.types:
                                    effectiveness_dictionary *= get_effectiveness(
                                        p2_types,
                                        p1_types
                                    )

                            if effectiveness_dictionary < 1:
                                type_disadvantage_wins.add(
                                    (self.p2.name, self.p1.name)
                                )
        else:
            # P2 ataca primeiro
            if move2.name == "Recover":
                hp = next_state.get_p2_current_hp()
                hp = min(self.p2.hp, hp + 50)
                next_state.set_p2_current_hp(hp)
            else:
                damage = calculate_damage(self.p2, self.p1, move2)
                old_hp1 = next_state.get_p1_current_hp()
                hp1 = old_hp1 - damage
                next_state.set_p1_current_hp(hp1)
                if old_hp1 > 0 and hp1 <= 0:
                        pokemon_ko[self.p2.name] = (
                            pokemon_ko.get(self.p2.name, 0) + 1
                            )
                        
                        # Contador de Vítória
                        battle_wins[(self.p2.name, self.p1.name)] = (
                            battle_wins.get((self.p2.name, self.p1.name), 0) + 1
                        )

                        # Contador de vezes em que um pokemon conseguiu dar KO no outro mesmo em desvantagem
                        if set(self.p1.types) != set(self.p2.types):
                            effectiveness_dictionary = 1
                            for p2_types in self.p2.types: 
                                for p1_types in self.p1.types:
                                    effectiveness_dictionary *= get_effectiveness(
                                        p2_types,
                                        p1_types
                                    )

                            if effectiveness_dictionary < 1:
                                type_disadvantage_wins.add(
                                    (self.p2.name, self.p1.name)
                                )
            
            # P1 ataca depois (se ainda estiver vivo)
            if next_state.get_p1_current_hp() > 0:
                if move1.name == "Recover":
                    hp = next_state.get_p1_current_hp()
                    hp = min(self.p1.hp, hp + 50)
                    next_state.set_p1_current_hp(hp)
                else:
                    damage = calculate_damage(self.p1, self.p2, move1)
                    old_hp2 = next_state.get_p2_current_hp()
                    hp2 = old_hp2 - damage
                    next_state.set_p2_current_hp(hp2)
                    if old_hp2 > 0 and hp2 <= 0:
                        pokemon_ko[self.p1.name] = (
                            pokemon_ko.get(self.p1.name, 0) + 1
                        )

                        # Contador de Vítória
                        battle_wins[(self.p1.name, self.p2.name)] = (
                            battle_wins.get((self.p1.name, self.p2.name), 0) + 1
                        )

                        # Contador de vezes em que um pokemon conseguiu dar KO no outro mesmo em desvantagem
                        if set(self.p1.types) != set(self.p2.types):
                            effectiveness_dictionary = 1
                            for p1_types in self.p1.types: 
                                for p2_types in self.p2.types:
                                    effectiveness_dictionary *= get_effectiveness(
                                        p1_types,
                                        p2_types
                                    )

                            if effectiveness_dictionary < 1:
                                type_disadvantage_wins.add(
                                    (self.p1.name, self.p2.name)
                                )

        # Verifica se alguém desmaiou e envia o próximo
        if next_state.get_p1_current_hp() <= 0:
            if not next_state.send_next_p1():
                return next_state  # Time 2 venceu
        
        if next_state.get_p2_current_hp() <= 0:
            if not next_state.send_next_p2():
                return next_state  # Time 1 venceu
        
        
        return next_state
    

class pokebattle:
    def __init__(self):
        self.graph = {}
        self.visited = set()
        self.queue = []
    
    def construct_graph(self, initial_state, max_states=50000):
        self.queue.append(initial_state)
        self.visited.add(initial_state)
        
        state_count = 0

        while self.queue and state_count < max_states:
            current_state = self.queue.pop(0)
            self.graph[current_state] = []
            state_count += 1
            
            # Print progress a cada 100 estados
            if state_count % 100 == 0:
                print(f"Batalhando {state_count} estados")
            
            for i in range(len(current_state.p1.moves)):
                    for j in range(len(current_state.p2.moves)):                       
                        next_state = current_state.step(i,j)
                        contador_inutil = 0
                        if next_state is not None:
                            contador_inutil += 1
                            #if next_state.is_p1_team_fainted():
                                #print("TIME 1 DERROTADO")

                            #if next_state.is_p2_team_fainted():
                                #print("TIME 2 DERROTADO")
                        if next_state is not None:
                            self.graph[current_state].append(next_state)
                            if next_state not in self.visited:
                                self.visited.add(next_state)
                                self.queue.append(next_state)
        print("\nDEBUG")
        print("Estados visitados:", len(self.visited))
        print("Estados Queue:", len(self.queue))


def analyze_team_battles(team1: List[Pokemon], team2: List[Pokemon], num_simulations: int = 100):
   
    results = {
        "team1_wins": 0,
        "team2_wins": 0,
        "draws": 0,
        "total_states": 0,
        "branches_per_state": []
    }
    
    print("\n" + "="*80)
    print("Trabalho do Grau B de Algoritmos e Estruturas Avançadas de Dados")
    print("="*80 + "\n")
    print(r"""
                                              ,'\
    _.----.        ____         ,'  _\   ___    ___     ____
_,-'       `.     |    |  /`.   \,-'    |   \  /   |   |    \  |`.
\      __    \    '-.  | /   `.  ___    |    \/    |   '-.   \ |  |
 \.    \ \   |  __  |  |/    ,','_  `.  |          | __  |    \|  |
   \    \/   /,' _`.|      ,' / / / /   |          ,' _`.|     |  |
    \     ,-'/  /   \    ,'   | \/ / ,`.|         /  /   \  |     |
     \    \ |   \_/  |   `-.  \    `'  /|  |    ||   \_/  | |\    |
      \    \ \      /       `-.`.___,-' |  |\  /| \      /  | |   |
       \    \ `.__,'|  |`-._    `|      |__| \/ |  `.__,'|  | |   |
        \_.-'       |__|    `-._ |              '-.|     '-.| |   |
                                `'                            '-._|

            """)
    
    # Apresentação dos times
    print(f"Time 1: {', '.join(p.name for p in team1)}")
    print(f"Time 2: {', '.join(p.name for p in team2)}\n")
    
    try:
        print("BATALHEM!")
        
        print(r"""
                                              
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣤⣶⣶⣿⣿⣿⣿⣿⣶⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀
⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⠀⠙⣿⣿⣿⣿⣿⣆⠀⠀
⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠿⢿⣧⡀⠀⢠⣿⠟⠛⠛⠿⣿⡆⠀
⠀⢰⣿⣿⣿⣿⣿⣿⠿⠟⠋⠉⠁⠀⠀⠀⠀⠀⠙⠿⠿⠟⠋⠀⠀⠀⣠⣿⠇⠀
⠀⢸⣿⣿⡿⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣾⠟⠋⠀⠀
⠀⢸⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣤⣴⣾⠿⠛⠉⠀⠀⠀⠀⠀
⠀⠈⢿⣷⣤⣤⣄⣠⣤⣤⣤⣤⣶⣶⣾⠿⠿⠛⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣄⠀⠀⠀⠀
⠀⢸⣿⡛⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀
⠀⠀⢻⣧⠀⠈⠙⠛⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀
⠀⠀⠈⢿⣧⠀⠀⠀⠀⠀⠀⠉⠙⠛⠻⠿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀
⠀⠀⠀⠀⠻⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⠟⠀⣠⣾⠟⠀⠀⠀
⠀⠀⠀⠀⠀⠈⠻⣷⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⢀⣤⣾⠟⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⠿⣶⣦⣤⣤⣤⣤⣤⣤⣶⡿⠟⠋⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀

            """)
        battle = pokebattle()
        initial_state = State(team1, team2)
        
        # Começa a construir o Grafo (max_state serve como debug)
        battle.construct_graph(initial_state, max_states=50000)
        
        print(f"Grafo montado\n")
        
        # Analisa todos os estados
        results["total_states"] = len(battle.graph)
        
        for state in battle.graph:
            # Verifica quem ganhou neste estado
            if state.is_p1_team_fainted():
                results["team2_wins"] += 1
            elif state.is_p2_team_fainted():
                results["team1_wins"] += 1
            else:
                # Se não há vitória ainda, registra ramificações
                num_branches = len(battle.graph[state])
                results["branches_per_state"].append(num_branches)
                if num_branches == 0:
                    results["draws"] += 1
        
        # Estatísticas finais
        
        print(f"\nESTATÍSTICAS:")
        print(f"Total de possibilidades exploradas: {results['total_states']}")
        
        if results['total_states'] > 0:
            rate_team1 = (results['team1_wins'] / results['total_states']) * 100
            rate_team2 = (results['team2_wins'] / results['total_states']) * 100
            
            print(f"PLACAR:")
            print(f"   Time 1: {results['team1_wins']} estados vencedores ({rate_team1:.2f}%)")
            print(f"   Time 2: {results['team2_wins']} estados vencedores ({rate_team2:.2f}%)")
            print(f"   Empates: {results['draws']}")
            
            if results['team1_wins'] > results['team2_wins']:
                print(f"\nVENCEDOR: TIME 1 (mais estados vencedores)")
            elif results['team2_wins'] > results['team1_wins']:
                print(f"\nVENCEDOR: TIME 2 (mais estados vencedores)")
            else:
                print(f"\nTIMES EMPATARAM")

            print("\nRANKING DE KOs:")

            total_kos = sum(pokemon_ko.values())
            top = 1
            for pokemon, kos in sorted(
                pokemon_ko.items(),
                key=lambda item: item[1],
                reverse=True
            ):
                
                print(
                    top,
                    pokemon,
                    f"{100 * kos / total_kos:.2f}% dos KOs"
                )
                top +=1
            
            print("\nBATALHAS VENCIDAS MESMO COM DESVANTAGEM DE TIPO:")
            for disadvantage, advantage in sorted(type_disadvantage_wins):
                print(f"{disadvantage} derrotou {advantage}")

            print("\nBatalhas que nunca conseguiram ser vencidas:")
            
            contador_else = 0
            for battle, wins in battle_wins.items():
                if wins == 0:
                    print(battle_wins)
                else:
                    contador_else +=1
            
            if contador_else > 0:
                print("Todos os Pokemons conseguiram sair com no mínimo uma vítória com todos os oponentes")
            
                
        
        
    except Exception as e:
        print(f"❌ Erro ao processar: {e}")
        import traceback
        traceback.print_exc()
    
    return results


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
    
    # Starta a batalha de times, passando os times e o número de simulações(turnos)
    results = analyze_team_battles(team1, team2, num_simulations=10000)

if __name__ == "__main__":
    main()
