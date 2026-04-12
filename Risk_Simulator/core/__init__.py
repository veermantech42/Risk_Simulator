"""
Core package - Contains the main Risk game logic and dice rolling mechanics.
"""

from .dice_roller import DiceRoller
from .game_rules import RiskGameRules

__all__ = ['DiceRoller', 'RiskGameRules']
