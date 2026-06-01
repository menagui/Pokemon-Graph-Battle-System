from enum import IntEnum
from dataclasses import dataclass
from typing import List
import math
import random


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
    def __init__(self, team1: List[Pokemon], team2: List[Pokemon], 
                 p1_team_idx: int = 0, p2_team_idx: int = 0,
                 p1_hp_list=None, p2_hp_list=None, 
                 p1_pp_list=None, p2_pp_list=None):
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
        
        # Pokémon ativos
        self.p1 = team1[p1_team_idx]
        self.p2 = team2[p2_team_idx]
        
        # HP de cada Pokémon do time
        if p1_hp_list is None:
            self.p1_hp_list = [100] * len(team1)
        else:
            self.p1_hp_list = p1_hp_list
            
        if p2_hp_list is None:
            self.p2_hp_list = [100] * len(team2)
        else:
            self.p2_hp_list = p2_hp_list
        
        # PP de cada Pokémon do time
        if p1_pp_list is None:
            self.p1_pp_list = []
            for pokemon in team1:
                pp_moves = [move.pp for move in pokemon.moves]
                self.p1_pp_list.append(pp_moves)
        else:
            self.p1_pp_list = p1_pp_list
            
        if p2_pp_list is None:
            self.p2_pp_list = []
            for pokemon in team2:
                pp_moves = [move.pp for move in pokemon.moves]
                self.p2_pp_list.append(pp_moves)
        else:
            self.p2_pp_list = p2_pp_list

    def __hash__(self):
        return hash((
            tuple(p.name for p in self.team1),
            self.p1_team_idx,
            tuple(self.p1_hp_list),
            tuple(tuple(pp) for pp in self.p1_pp_list),
            tuple(p.name for p in self.team2),
            self.p2_team_idx,
            tuple(self.p2_hp_list),
            tuple(tuple(pp) for pp in self.p2_pp_list)
        ))

    def __eq__(self, other):
        return (
            self.p1_team_idx == other.p1_team_idx and
            self.p1_hp_list == other.p1_hp_list and
            self.p1_pp_list == other.p1_pp_list and
            self.p2_team_idx == other.p2_team_idx and
            self.p2_hp_list == other.p2_hp_list and
            self.p2_pp_list == other.p2_pp_list
        )

    def get_p1_active(self) -> Pokemon:
        """Retorna o Pokémon ativo do time 1"""
        return self.team1[self.p1_team_idx]
    
    def get_p2_active(self) -> Pokemon:
        """Retorna o Pokémon ativo do time 2"""
        return self.team2[self.p2_team_idx]
    
    def get_p1_current_hp(self) -> int:
        """Retorna o HP atual do Pokémon ativo do time 1"""
        return self.p1_hp_list[self.p1_team_idx]
    
    def get_p2_current_hp(self) -> int:
        """Retorna o HP atual do Pokémon ativo do time 2"""
        return self.p2_hp_list[self.p2_team_idx]
    
    def set_p1_current_hp(self, hp: int):
        """Define o HP do Pokémon ativo do time 1"""
        self.p1_hp_list[self.p1_team_idx] = max(0, hp)
    
    def set_p2_current_hp(self, hp: int):
        """Define o HP do Pokémon ativo do time 2"""
        self.p2_hp_list[self.p2_team_idx] = max(0, hp)
    
    def send_next_p1(self) -> bool:
        """Envia o próximo Pokémon do time 1. Retorna True se conseguiu, False se não há mais"""
        for i in range(self.p1_team_idx + 1, len(self.team1)):
            if self.p1_hp_list[i] > 0:
                self.p1_team_idx = i
                self.p1 = self.team1[i]
                # Reseta PP do novo Pokémon
                self.p1_pp_list[i] = [move.pp for move in self.team1[i].moves]
                return True
        return False
    
    def send_next_p2(self) -> bool:
        """Envia o próximo Pokémon do time 2. Retorna True se conseguiu, False se não há mais"""
        for i in range(self.p2_team_idx + 1, len(self.team2)):
            if self.p2_hp_list[i] > 0:
                self.p2_team_idx = i
                self.p2 = self.team2[i]
                # Reseta PP do novo Pokémon
                self.p2_pp_list[i] = [move.pp for move in self.team2[i].moves]
                return True
        return False
    
    def is_p1_team_fainted(self) -> bool:
        """Verifica se todo o time 1 desmaiou"""
        return all(hp <= 0 for hp in self.p1_hp_list)
    
    def is_p2_team_fainted(self) -> bool:
        """Verifica se todo o time 2 desmaiou"""
        return all(hp <= 0 for hp in self.p2_hp_list)

    def step(self, move_index1: int, move_index2: int) -> 'State':
        """
        Executa um turno de batalha com troca automática de Pokémon
        Retorna o próximo estado, ou None se a batalha já acabou
        """
        # Cria novo estado copiando dados
        next_state = State(
            self.team1, self.team2,
            self.p1_team_idx, self.p2_team_idx,
            self.p1_hp_list.copy(),
            self.p2_hp_list.copy(),
            [pp.copy() for pp in self.p1_pp_list],
            [pp.copy() for pp in self.p2_pp_list]
        )
        
        # Verifica se há PP disponível
        if next_state.p1_pp_list[next_state.p1_team_idx][move_index1] <= 0:
            return None
        if next_state.p2_pp_list[next_state.p2_team_idx][move_index2] <= 0:
            return None
        
        # Reduz PP
        next_state.p1_pp_list[next_state.p1_team_idx][move_index1] -= 1
        next_state.p2_pp_list[next_state.p2_team_idx][move_index2] -= 1
        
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
                hp2 = next_state.get_p2_current_hp() - damage
                next_state.set_p2_current_hp(hp2)
            
            # P2 ataca depois (se ainda estiver vivo)
            if next_state.get_p2_current_hp() > 0:
                if move2.name == "Recover":
                    hp = next_state.get_p2_current_hp()
                    hp = min(self.p2.hp, hp + 50)
                    next_state.set_p2_current_hp(hp)
                else:
                    damage = calculate_damage(self.p2, self.p1, move2)
                    hp1 = next_state.get_p1_current_hp() - damage
                    next_state.set_p1_current_hp(hp1)
        else:
            # P2 ataca primeiro
            if move2.name == "Recover":
                hp = next_state.get_p2_current_hp()
                hp = min(self.p2.hp, hp + 50)
                next_state.set_p2_current_hp(hp)
            else:
                damage = calculate_damage(self.p2, self.p1, move2)
                hp1 = next_state.get_p1_current_hp() - damage
                next_state.set_p1_current_hp(hp1)
            
            # P1 ataca depois (se ainda estiver vivo)
            if next_state.get_p1_current_hp() > 0:
                if move1.name == "Recover":
                    hp = next_state.get_p1_current_hp()
                    hp = min(self.p1.hp, hp + 50)
                    next_state.set_p1_current_hp(hp)
                else:
                    damage = calculate_damage(self.p1, self.p2, move1)
                    hp2 = next_state.get_p2_current_hp() - damage
                    next_state.set_p2_current_hp(hp2)
        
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
    
    def construct_graph(self, initial_state, max_states=10000):
        self.queue.append(initial_state)
        self.visited.add(initial_state)
        
        state_count = 0

        while self.queue and state_count < max_states:
            current_state = self.queue.pop(0)
            self.graph[current_state] = []
            state_count += 1
            
            # Print progress a cada 100 estados
            if state_count % 100 == 0:
                print(f"      ⏳ Processando... {state_count} estados")
            
            for i in range(len(current_state.p1.moves)):
                    for j in range(len(current_state.p2.moves)):                       
                        next_state = current_state.step(i,j)
                        if next_state is not None:
                            self.graph[current_state].append(next_state)
                            if next_state not in self.visited:
                                self.visited.add(next_state)
                                self.queue.append(next_state)


def analyze_battles(team1, team2):
    """Analisa batalhas entre todos os pares de Pokémon dos dois times"""
    results = {
        "team1_wins": 0,
        "team2_wins": 0,
        "pokemon_stats": {},
        "infinite_battles": [],
        "guaranteed_wins": []
    }
    
    # Inicializa estatísticas por Pokémon
    for p in team1 + team2:
        results["pokemon_stats"][p.name] = {
            "wins": 0,
            "losses": 0,
            "draws": 0,
            "winrate": 0.0
        }
    
    print("\n" + "="*80)
    print("ANÁLISE DE BATALHAS POKÉMON")
    print("="*80 + "\n")
    
    # Testa cada Pokémon do time 1 contra cada um do time 2
    for p1 in team1:
        for p2 in team2:
            print(f"\n📊 Analisando: {p1.name} vs {p2.name}")
            print(f"   Tipos P1: {[Type(t).name for t in p1.types]}")
            print(f"   Tipos P2: {[Type(t).name for t in p2.types]}")
            
            battle = pokebattle()
            initial_state = State(p1, p2)
            
            try:
                print("   ⏳ Construindo grafo de estados...")
                battle.construct_graph(initial_state)
                print(f"   ✓ Grafo construído!")
                
                # Conta estados vencedores
                p1_wins = 0
                p2_wins = 0
                infinite = 0
                
                for state in battle.graph:
                    # Verifica estados finais
                    if state.hp1 <= 0:
                        p2_wins += 1
                    elif state.hp2 <= 0:
                        p1_wins += 1
                    # Estados sem saída (possível infinito)
                    elif len(battle.graph[state]) == 0:
                        infinite += 1
                
                total_states = len(battle.graph)
                print(f"   Total de turnos: {total_states}")
                print(f"   turnos com vitória P1: {p1_wins}")
                print(f"   turnos com vitória P2: {p2_wins}")
                
                if infinite > 0:
                    print(f"   ⚠️ POSSÍVEL ESTADO INTERMINÁVEL: {infinite} estado(s)")
                    results["infinite_battles"].append(f"{p1.name} vs {p2.name}")
                
                # Calcula taxa de vitória
                if p1_wins > p2_wins:
                    results["pokemon_stats"][p1.name]["wins"] += 1
                    results["pokemon_stats"][p2.name]["losses"] += 1
                    results["team1_wins"] += 1
                    print(f"   ✅ {p1.name} tem vantagem!")
                elif p2_wins > p1_wins:
                    results["pokemon_stats"][p2.name]["wins"] += 1
                    results["pokemon_stats"][p1.name]["losses"] += 1
                    results["team2_wins"] += 1
                    print(f"   ✅ {p2.name} tem vantagem!")
                else:
                    results["pokemon_stats"][p1.name]["draws"] += 1
                    results["pokemon_stats"][p2.name]["draws"] += 1
                    print(f"   🤝 Empate equilibrado!")
                    
            except Exception as e:
                print(f"   ❌ Erro ao processar: {e}")
    
    # Calcula estatísticas finais
    print("\n" + "="*80)
    print("RESUMO GERAL")
    print("="*80)
    print(f"\n🏆 PLACAR FINAL:")
    print(f"   Time 1 vitórias: {results['team1_wins']}")
    print(f"   Time 2 vitórias: {results['team2_wins']}")
    
    total_battles = results['team1_wins'] + results['team2_wins']
    if total_battles > 0:
        team1_rate = (results['team1_wins'] / total_battles) * 100
        team2_rate = (results['team2_wins'] / total_battles) * 100
        print(f"   Taxa Time 1: {team1_rate:.1f}%")
        print(f"   Taxa Time 2: {team2_rate:.1f}%")
        
        winner = "TIME 1" if results['team1_wins'] > results['team2_wins'] else "TIME 2"
        print(f"   🥇 VENCEDOR GERAL: {winner}")
    
    # Melhor Pokémon
    print(f"\n⭐ MELHOR DESEMPENHO:")
    best_pokemon = max(results["pokemon_stats"].items(), 
                       key=lambda x: x[1]["wins"])
    print(f"   {best_pokemon[0]}: {best_pokemon[1]['wins']} vitórias")
    
    # Piores matchups
    print(f"\n❌ PIOR DESEMPENHO:")
    worst_pokemon = min(results["pokemon_stats"].items(), 
                        key=lambda x: x[1]["wins"])
    print(f"   {worst_pokemon[0]}: {worst_pokemon[1]['losses']} derrotas")
    
    if results["infinite_battles"]:
        print(f"\n⚠️ BATALHAS POTENCIALMENTE INFINITAS:")
        for battle in results["infinite_battles"]:
            print(f"   - {battle}")
    
    return results


def simulate_team_battle(team1: List[Pokemon], team2: List[Pokemon], max_turns: int = 100) -> str:
    """
    Simula uma batalha entre dois times com trocar automática.
    Retorna 'team1' se o time 1 vencer, 'team2' se o time 2 vencer, ou 'draw' se empatar
    """
    state = State(team1, team2)
    
    for turn in range(max_turns):
        # Escolhe movimentos aleatórios
        p1_pokemon = state.get_p1_active()
        p2_pokemon = state.get_p2_active()
        
        move_idx1 = random.randint(0, len(p1_pokemon.moves) - 1)
        move_idx2 = random.randint(0, len(p2_pokemon.moves) - 1)
        
        # Tenta fazer o passo
        next_state = state.step(move_idx1, move_idx2)
        
        if next_state is None:
            return 'draw'
        
        state = next_state
        
        # Verifica se alguém perdeu todo o time
        if state.is_p1_team_fainted():
            return 'team2'
        if state.is_p2_team_fainted():
            return 'team1'
    
    # Se chegou aqui, foi um empate/draw
    return 'draw'


def analyze_team_battles(team1: List[Pokemon], team2: List[Pokemon], num_simulations: int = 100):
    """Analisa batalhas entre dois times completos"""
    results = {
        "team1_wins": 0,
        "team2_wins": 0,
        "draws": 0,
        "pokemon_stats": {}
    }
    
    # Inicializa estatísticas
    for p in team1 + team2:
        results["pokemon_stats"][p.name] = {"wins": 0}
    
    print("\n" + "="*80)
    print(f"SIMULAÇÃO DE BATALHAS EM EQUIPE - {num_simulations} COMBATES")
    print("="*80 + "\n")
    
    print(f"Time 1: {', '.join(p.name for p in team1)}")
    print(f"Time 2: {', '.join(p.name for p in team2)}\n")
    
    print(f"Executando {num_simulations} simulações...", end="", flush=True)
    
    for i in range(num_simulations):
        if (i + 1) % 10 == 0:
            print(f"\r{i + 1}/{num_simulations}", end="", flush=True)
        
        winner = simulate_team_battle(team1, team2)
        
        if winner == 'team1':
            results['team1_wins'] += 1
        elif winner == 'team2':
            results['team2_wins'] += 1
        else:
            results['draws'] += 1
    
    print(f"\r✓ {num_simulations} simulações concluídas!              ")
    
    # Estatísticas finais
    print("\n" + "="*80)
    print("RESULTADO FINAL")
    print("="*80)
    print(f"\n🏆 PLACAR:")
    print(f"   Time 1: {results['team1_wins']} vitórias ({(results['team1_wins']/num_simulations)*100:.1f}%)")
    print(f"   Time 2: {results['team2_wins']} vitórias ({(results['team2_wins']/num_simulations)*100:.1f}%)")
    print(f"   Empates: {results['draws']} ({(results['draws']/num_simulations)*100:.1f}%)")
    
    if results['team1_wins'] > results['team2_wins']:
        print(f"\n   🥇 VENCEDOR: TIME 1")
    elif results['team2_wins'] > results['team1_wins']:
        print(f"\n   🥇 VENCEDOR: TIME 2")
    else:
        print(f"\n   🤝 TIMES EQUILIBRADOS")
    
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
    
    # Executa análise com times completos
    results = analyze_team_battles(team1, team2, num_simulations=10000)

if __name__ == "__main__":
    main()
