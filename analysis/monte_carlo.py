"""
Monte Carlo Simulation Module

Simulates battles with all possible troop combinations up to 20 troops.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.game_rules import RiskGameRules


class MonteCarloSimulation:
    """Runs Monte Carlo simulations for Risk battles."""
    
    @staticmethod
    def simulate_battles(max_troops=20, simulations_per_combo=1000):
        """
        Simulate all possible battle combinations up to max_troops.
        
        Args:
            max_troops (int): Maximum number of troops for either side
            simulations_per_combo (int): Number of simulations per troop combo
            
        Returns:
            dict: Results organized by attacker and defender counts
        """
        results = {}
        total_combos = (max_troops * (max_troops + 1)) // 2
        combo_count = 0
        
        for attacker in range(1, max_troops + 1):
            results[attacker] = {}
            for defender in range(1, max_troops + 1):
                combo_count += 1
                
                # Run simulations for this combination
                attacker_wins = 0
                total_attacker_losses = 0
                total_defender_losses = 0
                
                for _ in range(simulations_per_combo):
                    battle_results = RiskGameRules.resolve_full_battle(attacker, defender)
                    
                    if battle_results['winner'] == 'Attacker':
                        attacker_wins += 1
                    
                    total_attacker_losses += battle_results['attacker_casualties']
                    total_defender_losses += battle_results['defender_casualties']
                
                # Calculate statistics
                results[attacker][defender] = {
                    'attacker_win_rate': (attacker_wins / simulations_per_combo) * 100,
                    'defender_win_rate': ((simulations_per_combo - attacker_wins) / simulations_per_combo) * 100,
                    'avg_attacker_losses': total_attacker_losses / simulations_per_combo,
                    'avg_defender_losses': total_defender_losses / simulations_per_combo,
                }
        
        return results
    
    @staticmethod
    def get_attacker_win_probability_matrix(max_troops=20, simulations_per_combo=1000):
        """
        Get a matrix of attacker win probabilities.
        
        Args:
            max_troops (int): Maximum troops
            simulations_per_combo (int): Simulations per combo
            
        Returns:
            list: 2D list where [i][j] is probability attacker with i troops beats defender with j troops
        """
        results = MonteCarloSimulation.simulate_battles(max_troops, simulations_per_combo)
        
        matrix = []
        for attacker in range(1, max_troops + 1):
            row = []
            for defender in range(1, max_troops + 1):
                win_prob = results[attacker][defender]['attacker_win_rate']
                row.append(win_prob)
            matrix.append(row)
        
        return matrix
    
    @staticmethod
    def get_attacker_loss_matrix(max_troops=20, simulations_per_combo=1000):
        """
        Get a matrix of average attacker losses.
        
        Args:
            max_troops (int): Maximum troops
            simulations_per_combo (int): Simulations per combo
            
        Returns:
            list: 2D list where [i][j] is average losses for attacker with i troops vs defender with j troops
        """
        results = MonteCarloSimulation.simulate_battles(max_troops, simulations_per_combo)
        
        matrix = []
        for attacker in range(1, max_troops + 1):
            row = []
            for defender in range(1, max_troops + 1):
                avg_losses = results[attacker][defender]['avg_attacker_losses']
                row.append(avg_losses)
            matrix.append(row)
        
        return matrix
