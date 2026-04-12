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
    def simulate_battles(max_troops=20, simulations_per_combo=1000, verbose=True):
        """
        Simulate all possible battle combinations up to max_troops.
        
        Args:
            max_troops (int): Maximum number of troops for either side
            simulations_per_combo (int): Number of simulations per troop combo
            verbose (bool): Print progress and results
            
        Returns:
            dict: Results organized by attacker and defender counts
        """
        results = {}
        total_combos = (max_troops * (max_troops + 1)) // 2
        combo_count = 0
        skipped_combos = 0
        
        if verbose:
            print("\n" + "=" * 70)
            print("MONTE CARLO SIMULATION - ATTACKER WIN PROBABILITY")
            print("=" * 70)
            print(f"Testing all troop combinations up to {max_troops} troops.")
            print(f"Running {simulations_per_combo} simulations per combination.")
            print(f"Total combinations to test: {total_combos}\n")
        
        for attacker in range(1, max_troops + 1):
            results[attacker] = {}
            full_win_count = 0  # Track consecutive 100% wins
            
            for defender in range(1, max_troops + 1):
                combo_count += 1
                
                # Check if we should skip this combo due to guaranteed win
                # If last 3 defenders were 100% wins, assume rest will be too
                if full_win_count >= 3:
                    # Fill remaining with 100% attacker win
                    attacker_win_rate = 100.0
                    defender_win_rate = 0.0
                    results[attacker][defender] = {
                        'attacker_win_rate': attacker_win_rate,
                        'defender_win_rate': defender_win_rate,
                        'avg_attacker_losses': 0,  # Placeholder
                        'avg_defender_losses': 0,  # Placeholder
                    }
                    skipped_combos += 1
                    
                    if verbose:
                        progress = (combo_count / total_combos) * 100
                        attacker_str = f"{attacker:2d}".ljust(2)
                        defender_str = f"{defender:2d}".ljust(2)
                        print(f"[{combo_count:4d}/{total_combos}] {attacker_str}A vs {defender_str}D: "
                              f"Attacker {attacker_win_rate:5.1f}% | Defender {defender_win_rate:5.1f}% ✓✓✓ [SKIPPED]")
                    continue
                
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
                attacker_win_rate = (attacker_wins / simulations_per_combo) * 100
                defender_win_rate = ((simulations_per_combo - attacker_wins) / simulations_per_combo) * 100
                
                results[attacker][defender] = {
                    'attacker_win_rate': attacker_win_rate,
                    'defender_win_rate': defender_win_rate,
                    'avg_attacker_losses': total_attacker_losses / simulations_per_combo,
                    'avg_defender_losses': total_defender_losses / simulations_per_combo,
                }
                
                # Track 100% wins
                if attacker_win_rate >= 99.5:  # Close enough to 100%
                    full_win_count += 1
                else:
                    full_win_count = 0  # Reset if not a full win
                
                # Print progress
                if verbose:
                    # Print with progress indicator
                    progress = (combo_count / total_combos) * 100
                    attacker_str = f"{attacker:2d}".ljust(2)
                    defender_str = f"{defender:2d}".ljust(2)
                    
                    # Color indicator based on win probability
                    if attacker_win_rate > 60:
                        indicator = "✓✓✓"  # Attacker favored
                    elif attacker_win_rate > 40:
                        indicator = "==="  # Even odds
                    else:
                        indicator = "✗✗✗"  # Defender favored
                    
                    print(f"[{combo_count:4d}/{total_combos}] {attacker_str}A vs {defender_str}D: "
                          f"Attacker {attacker_win_rate:5.1f}% | Defender {defender_win_rate:5.1f}% {indicator}")
        
        if verbose:
            print("\n" + "=" * 70)
            print(f"SIMULATION COMPLETE")
            print(f"Simulations run: {combo_count - skipped_combos}/{total_combos}")
            print(f"Combinations skipped (100% win detection): {skipped_combos}")
            print("=" * 70 + "\n")
        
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
