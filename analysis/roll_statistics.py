"""
Statistics Module

Analyzes dice rolls and calculates probabilities.
"""

from collections import Counter
from .roll_logger import RollLogger


class RollStatistics:
    """Analyzes roll statistics from logged data."""
    
    @staticmethod
    def get_roll_distribution(num_dice=None):
        """
        Get the distribution of roll sums.
        
        Args:
            num_dice (int, optional): Filter by number of dice. If None, analyze all.
            
        Returns:
            dict: Distribution of sums with counts and percentages
        """
        rolls = RollLogger.read_rolls_log()
        
        if not rolls:
            return {}
        
        if num_dice is not None:
            rolls = [r for r in rolls if r['num_dice'] == num_dice]
        
        if not rolls:
            return {}
        
        sums = [r['sum'] for r in rolls]
        sum_counts = Counter(sums)
        total = len(sums)
        
        distribution = {}
        for sum_val in sorted(sum_counts.keys()):
            count = sum_counts[sum_val]
            distribution[sum_val] = {
                'count': count,
                'percentage': (count / total) * 100
            }
        
        return distribution
    
    @staticmethod
    def get_individual_die_distribution(num_dice=None):
        """
        Get the distribution of individual die values.
        
        Args:
            num_dice (int, optional): Filter by number of dice.
            
        Returns:
            dict: Distribution of individual die values
        """
        rolls = RollLogger.read_rolls_log()
        
        if not rolls:
            return {}
        
        if num_dice is not None:
            rolls = [r for r in rolls if r['num_dice'] == num_dice]
        
        if not rolls:
            return {}
        
        all_dice = []
        for roll in rolls:
            all_dice.extend(roll['rolls'])
        
        die_counts = Counter(all_dice)
        total = len(all_dice)
        
        distribution = {}
        for die_val in sorted(die_counts.keys()):
            count = die_counts[die_val]
            distribution[die_val] = {
                'count': count,
                'percentage': (count / total) * 100
            }
        
        return distribution
    
    @staticmethod
    def get_battle_win_statistics():
        """
        Get statistics about battle outcomes.
        
        Returns:
            dict: Win statistics and trends
        """
        battles = RollLogger.read_battles_log()
        
        if not battles:
            return {'total_battles': 0}
        
        attacker_wins = sum(1 for b in battles if b['winner'] == 'Attacker')
        defender_wins = sum(1 for b in battles if b['winner'] == 'Defender')
        total = len(battles)
        
        return {
            'total_battles': total,
            'attacker_wins': attacker_wins,
            'defender_wins': defender_wins,
            'attacker_win_rate': (attacker_wins / total) * 100 if total > 0 else 0,
            'defender_win_rate': (defender_wins / total) * 100 if total > 0 else 0,
        }
    
    @staticmethod
    def get_summary():
        """
        Get a summary of all roll statistics.
        
        Returns:
            dict: Summary statistics
        """
        rolls = RollLogger.read_rolls_log()
        
        if not rolls:
            return {'total_rolls': 0}
        
        return {
            'total_rolls': len(rolls),
            'average_sum': sum(r['sum'] for r in rolls) / len(rolls),
            'distribution_by_dice': {
                1: RollStatistics.get_roll_distribution(1),
                2: RollStatistics.get_roll_distribution(2),
                3: RollStatistics.get_roll_distribution(3),
            },
            'battle_stats': RollStatistics.get_battle_win_statistics()
        }
