"""
Risk Game Rules Module

Implements the rules for Risk board game dice rolls and battle resolution.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analysis.roll_logger import RollLogger


class RiskGameRules:
    """Handles the rules and logic for Risk battles."""
    
    # Maximum dice for attacking and defending
    MAX_ATTACKER_DICE = 3
    MAX_DEFENDER_DICE = 2
    
    @staticmethod
    def get_attacker_dice_count(attacking_troops):
        """
        Determine the number of dice the attacker rolls.
        
        Args:
            attacking_troops (int): Number of attacking troops
            
        Returns:
            int: Number of dice to roll (1-3)
        """
        if attacking_troops <= 0:
            return 0
        elif attacking_troops == 1:
            return 1
        elif attacking_troops == 2:
            return 2
        else:  # 3 or more
            return RiskGameRules.MAX_ATTACKER_DICE
    
    @staticmethod
    def get_defender_dice_count(defending_troops):
        """
        Determine the number of dice the defender rolls.
        
        Args:
            defending_troops (int): Number of defending troops
            
        Returns:
            int: Number of dice to roll (1-2)
        """
        if defending_troops <= 0:
            return 0
        elif defending_troops == 1:
            return 1
        else:  # 2 or more
            return RiskGameRules.MAX_DEFENDER_DICE
    
    @staticmethod
    def resolve_battle_round(attacker_rolls, defender_rolls):
        """
        Resolve a single round of battle between attacker and defender dice rolls.
        
        Args:
            attacker_rolls (list): List of attacker's dice values
            defender_rolls (list): List of defender's dice values
            
        Returns:
            tuple: (attacker_casualties, defender_casualties)
        """
        attacker_casualties = 0
        defender_casualties = 0
        
        # Sort rolls in descending order
        attacker_sorted = sorted(attacker_rolls, reverse=True)
        defender_sorted = sorted(defender_rolls, reverse=True)
        
        # Compare dice one by one
        comparisons = min(len(attacker_sorted), len(defender_sorted))
        
        for i in range(comparisons):
            attacker_die = attacker_sorted[i]
            defender_die = defender_sorted[i]
            
            if attacker_die > defender_die:
                defender_casualties += 1
            else:
                # Ties go to defender
                attacker_casualties += 1
        
        return attacker_casualties, defender_casualties
    
    @staticmethod
    def resolve_full_battle(attacking_troops, defending_troops):
        """
        Resolve a full battle by simulating multiple rounds.
        
        Args:
            attacking_troops (int): Starting number of attacking troops
            defending_troops (int): Starting number of defending troops
            
        Returns:
            dict: Battle results with winner, remaining troops, and casualties
        """
        from .dice_roller import DiceRoller
        
        attacker_remaining = attacking_troops
        defender_remaining = defending_troops
        total_attacker_casualties = 0
        total_defender_casualties = 0
        round_count = 0
        
        # Battle continues until one side has no troops
        while attacker_remaining > 0 and defender_remaining > 0:
            round_count += 1
            
            # Determine number of dice for each side
            attacker_dice_count = RiskGameRules.get_attacker_dice_count(attacker_remaining)
            defender_dice_count = RiskGameRules.get_defender_dice_count(defender_remaining)
            
            # Roll dice
            attacker_rolls = DiceRoller.roll_dice(attacker_dice_count, "battle")
            defender_rolls = DiceRoller.roll_dice(defender_dice_count, "battle")
            
            # Resolve round
            attacker_casualties, defender_casualties = RiskGameRules.resolve_battle_round(
                attacker_rolls, defender_rolls
            )
            
            attacker_remaining -= attacker_casualties
            defender_remaining -= defender_casualties
            total_attacker_casualties += attacker_casualties
            total_defender_casualties += defender_casualties
        
        # Determine winner
        if attacker_remaining > 0:
            winner = "Attacker"
            winner_troops = attacker_remaining
        else:
            winner = "Defender"
            winner_troops = defender_remaining
        
        results = {
            "winner": winner,
            "attacker_remaining": attacker_remaining,
            "defender_remaining": defender_remaining,
            "attacker_casualties": total_attacker_casualties,
            "defender_casualties": total_defender_casualties,
            "rounds": round_count,
            "initial_attackers": attacking_troops,
            "initial_defenders": defending_troops,
        }
        
        # Log the battle
        RollLogger.log_battle(attacking_troops, defending_troops, results)
        
        return results
