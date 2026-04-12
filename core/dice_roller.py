"""
Dice Roller Module

Handles dice rolling mechanics for Risk battles.
"""

import random
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from analysis.roll_logger import RollLogger


class DiceRoller:
    """Handles all dice rolling operations."""
    
    # Class variable to control logging
    enable_logging = True
    
    @staticmethod
    def roll_die():
        """
        Roll a single six-sided die.
        
        Returns:
            int: Random value from 1 to 6
        """
        return random.randint(1, 6)
    
    @staticmethod
    def roll_dice(num_dice, roll_type="battle"):
        """
        Roll multiple dice.
        
        Args:
            num_dice (int): Number of dice to roll
            roll_type (str): Type of roll ("single" or "battle")
            
        Returns:
            list: List of die values
        """
        if num_dice <= 0:
            return []
        
        rolls = [DiceRoller.roll_die() for _ in range(num_dice)]
        
        # Log the roll if logging is enabled
        if DiceRoller.enable_logging:
            RollLogger.log_roll(num_dice, rolls, roll_type)
        
        return rolls
    
    @staticmethod
    def format_rolls(rolls):
        """
        Format dice rolls for display.
        
        Args:
            rolls (list): List of die values
            
        Returns:
            str: Formatted string representation
        """
        if not rolls:
            return "No dice rolled"
        return ", ".join(str(die) for die in rolls)
