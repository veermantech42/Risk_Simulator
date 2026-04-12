"""
Visualization Module

Creates visualizations of dice roll statistics and Monte Carlo simulation results.
"""

try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False

from .roll_statistics import RollStatistics
from .monte_carlo import MonteCarloSimulation


class Visualizer:
    """Creates visualizations for Risk simulator data."""
    
    @staticmethod
    def check_matplotlib():
        """Check if matplotlib is available."""
        if not MATPLOTLIB_AVAILABLE:
            print("Warning: matplotlib not installed. Install with: pip install matplotlib")
            return False
        return True
    
    @staticmethod
    def plot_roll_distribution(num_dice=None, save_file=None):
        """
        Plot the distribution of roll sums.
        
        Args:
            num_dice (int, optional): Filter by number of dice
            save_file (str, optional): File path to save the figure
        """
        if not Visualizer.check_matplotlib():
            return False
        
        distribution = RollStatistics.get_roll_distribution(num_dice)
        
        if not distribution:
            print("No roll data available.")
            return False
        
        sums = list(distribution.keys())
        percentages = [distribution[s]['percentage'] for s in sums]
        
        plt.figure(figsize=(10, 6))
        plt.bar(sums, percentages, color='steelblue', edgecolor='black', alpha=0.7)
        
        title = f"Distribution of {num_dice}-Dice Sums" if num_dice else "Distribution of Roll Sums"
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xlabel("Sum Value", fontsize=12)
        plt.ylabel("Probability (%)", fontsize=12)
        plt.xticks(sums)
        plt.grid(axis='y', alpha=0.3)
        
        if save_file:
            plt.savefig(save_file, dpi=300, bbox_inches='tight')
            print(f"Saved to {save_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    
    @staticmethod
    def plot_attacker_win_probability(max_troops=20, save_file=None):
        """
        Plot heatmap of attacker win probabilities.
        
        Args:
            max_troops (int): Maximum troops to simulate
            save_file (str, optional): File path to save the figure
        """
        if not Visualizer.check_matplotlib():
            return False
        
        print("Running Monte Carlo simulations... (this may take a while)")
        matrix = MonteCarloSimulation.get_attacker_win_probability_matrix(max_troops, simulations_per_combo=100)
        
        fig, ax = plt.subplots(figsize=(12, 10))
        
        im = ax.imshow(matrix, cmap='RdYlGn', aspect='auto', vmin=0, vmax=100)
        
        ax.set_xticks(range(max_troops))
        ax.set_yticks(range(max_troops))
        ax.set_xticklabels(range(1, max_troops + 1))
        ax.set_yticklabels(range(1, max_troops + 1))
        
        ax.set_xlabel('Defender Troops', fontsize=12, fontweight='bold')
        ax.set_ylabel('Attacker Troops', fontsize=12, fontweight='bold')
        ax.set_title('Attacker Win Probability (%)', fontsize=14, fontweight='bold')
        
        # Add colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Win Probability (%)', rotation=270, labelpad=20)
        
        # Add text annotations for ALL cells showing percentages
        for i in range(max_troops):
            for j in range(max_troops):
                value = matrix[i][j]
                # Use white text for dark colors, black for light colors
                text_color = "white" if value > 50 else "black"
                ax.text(j, i, f'{value:.0f}%',
                       ha="center", va="center", color=text_color, fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        
        if save_file:
            plt.savefig(save_file, dpi=300, bbox_inches='tight')
            print(f"Saved to {save_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    
    @staticmethod
    def plot_attacker_losses(max_troops=20, save_file=None):
        """
        Plot heatmap of average attacker losses.
        
        Args:
            max_troops (int): Maximum troops to simulate
            save_file (str, optional): File path to save the figure
        """
        if not Visualizer.check_matplotlib():
            return False
        
        print("Running Monte Carlo simulations... (this may take a while)")
        matrix = MonteCarloSimulation.get_attacker_loss_matrix(max_troops, simulations_per_combo=100)
        
        fig, ax = plt.subplots(figsize=(12, 10))
        
        im = ax.imshow(matrix, cmap='YlOrRd', aspect='auto')
        
        ax.set_xticks(range(max_troops))
        ax.set_yticks(range(max_troops))
        ax.set_xticklabels(range(1, max_troops + 1))
        ax.set_yticklabels(range(1, max_troops + 1))
        
        ax.set_xlabel('Defender Troops', fontsize=12, fontweight='bold')
        ax.set_ylabel('Attacker Troops', fontsize=12, fontweight='bold')
        ax.set_title('Average Attacker Casualties', fontsize=14, fontweight='bold')
        
        # Add colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Average Casualties', rotation=270, labelpad=20)
        
        plt.tight_layout()
        
        if save_file:
            plt.savefig(save_file, dpi=300, bbox_inches='tight')
            print(f"Saved to {save_file}")
        else:
            plt.show()
        
        plt.close()
        return True
    
    @staticmethod
    def plot_battle_win_statistics(save_file=None):
        """
        Plot battle win statistics.
        
        Args:
            save_file (str, optional): File path to save the figure
        """
        if not Visualizer.check_matplotlib():
            return False
        
        stats = RollStatistics.get_battle_win_statistics()
        
        if stats.get('total_battles', 0) == 0:
            print("No battle data available.")
            return False
        
        fig, ax = plt.subplots(figsize=(8, 6))
        
        labels = ['Attacker Wins', 'Defender Wins']
        sizes = [stats['attacker_wins'], stats['defender_wins']]
        colors = ['#ff9999', '#66b3ff']
        explode = (0.05, 0.05)
        
        ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
               shadow=True, startangle=90, textprops={'fontsize': 12})
        
        ax.set_title(f"Battle Win Distribution (Total: {stats['total_battles']})",
                    fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        if save_file:
            plt.savefig(save_file, dpi=300, bbox_inches='tight')
            print(f"Saved to {save_file}")
        else:
            plt.show()
        
        plt.close()
        return True
