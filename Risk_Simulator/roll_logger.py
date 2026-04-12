"""
Roll Logger Module

Handles logging and tracking of all dice rolls and battle events.
"""

import csv
import os
from datetime import datetime
from pathlib import Path


class RollLogger:
    """Manages logging of dice rolls and battle events."""
    
    LOG_DIR = "roll_logs"
    ROLLS_LOG_FILE = "rolls_history.csv"
    BATTLES_LOG_FILE = "battles_history.csv"
    
    @staticmethod
    def ensure_log_directory():
        """Create log directory if it doesn't exist."""
        if not os.path.exists(RollLogger.LOG_DIR):
            os.makedirs(RollLogger.LOG_DIR)
    
    @staticmethod
    def log_roll(num_dice, roll_results, roll_type="single"):
        """
        Log a dice roll event.
        
        Args:
            num_dice (int): Number of dice rolled
            roll_results (list): List of die values
            roll_type (str): Type of roll ("single" or "battle")
        """
        RollLogger.ensure_log_directory()
        
        log_path = os.path.join(RollLogger.LOG_DIR, RollLogger.ROLLS_LOG_FILE)
        
        file_exists = os.path.exists(log_path)
        
        with open(log_path, 'a', newline='') as f:
            writer = csv.writer(f)
            
            if not file_exists:
                writer.writerow(['timestamp', 'num_dice', 'rolls', 'sum', 'roll_type'])
            
            writer.writerow([
                datetime.now().isoformat(),
                num_dice,
                ','.join(str(r) for r in roll_results),
                sum(roll_results),
                roll_type
            ])
    
    @staticmethod
    def log_battle(initial_attackers, initial_defenders, results):
        """
        Log a battle event.
        
        Args:
            initial_attackers (int): Initial attacker troops
            initial_defenders (int): Initial defender troops
            results (dict): Battle results dictionary
        """
        RollLogger.ensure_log_directory()
        
        log_path = os.path.join(RollLogger.LOG_DIR, RollLogger.BATTLES_LOG_FILE)
        
        file_exists = os.path.exists(log_path)
        
        with open(log_path, 'a', newline='') as f:
            writer = csv.writer(f)
            
            if not file_exists:
                writer.writerow([
                    'timestamp',
                    'initial_attackers',
                    'initial_defenders',
                    'attacker_remaining',
                    'defender_remaining',
                    'attacker_casualties',
                    'defender_casualties',
                    'rounds',
                    'winner'
                ])
            
            writer.writerow([
                datetime.now().isoformat(),
                initial_attackers,
                initial_defenders,
                results['attacker_remaining'],
                results['defender_remaining'],
                results['attacker_casualties'],
                results['defender_casualties'],
                results['rounds'],
                results['winner']
            ])
    
    @staticmethod
    def read_rolls_log():
        """
        Read all logged rolls.
        
        Returns:
            list: List of roll dictionaries
        """
        log_path = os.path.join(RollLogger.LOG_DIR, RollLogger.ROLLS_LOG_FILE)
        
        if not os.path.exists(log_path):
            return []
        
        rolls = []
        with open(log_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['num_dice'] = int(row['num_dice'])
                row['rolls'] = [int(r) for r in row['rolls'].split(',')]
                row['sum'] = int(row['sum'])
                rolls.append(row)
        
        return rolls
    
    @staticmethod
    def read_battles_log():
        """
        Read all logged battles.
        
        Returns:
            list: List of battle dictionaries
        """
        log_path = os.path.join(RollLogger.LOG_DIR, RollLogger.BATTLES_LOG_FILE)
        
        if not os.path.exists(log_path):
            return []
        
        battles = []
        with open(log_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                for key in ['initial_attackers', 'initial_defenders', 'attacker_remaining',
                           'defender_remaining', 'attacker_casualties', 'defender_casualties', 'rounds']:
                    row[key] = int(row[key])
                battles.append(row)
        
        return battles
    
    @staticmethod
    def clear_logs():
        """Clear all log files."""
        RollLogger.ensure_log_directory()
        
        rolls_path = os.path.join(RollLogger.LOG_DIR, RollLogger.ROLLS_LOG_FILE)
        battles_path = os.path.join(RollLogger.LOG_DIR, RollLogger.BATTLES_LOG_FILE)
        
        if os.path.exists(rolls_path):
            os.remove(rolls_path)
        if os.path.exists(battles_path):
            os.remove(battles_path)
