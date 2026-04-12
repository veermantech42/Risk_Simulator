"""
Risk Dice Roller Simulator - Main Entry Point

A command-line interface for simulating Risk board game dice rolls and battles.
"""

from core.dice_roller import DiceRoller
from core.game_rules import RiskGameRules
from analysis.roll_logger import RollLogger
from analysis.roll_statistics import RollStatistics
from analysis.visualization import Visualizer


def clear_screen():
    """Clear the console screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def print_separator(char="-", length=60):
    """Print a separator line."""
    print(char * length)


def print_header(title):
    """Print a formatted header."""
    print_separator("=", 60)
    print(f"{title.center(60)}")
    print_separator("=", 60)


def single_roll_mode():
    """Simulate a single dice roll."""
    clear_screen()
    print_header("SINGLE ROLL MODE")
    
    while True:
        try:
            num_dice = int(input("\nHow many dice to roll? (1-3): "))
            if num_dice < 1 or num_dice > 3:
                print("Invalid input. Please enter 1, 2, or 3.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    rolls = DiceRoller.roll_dice(num_dice, "single")
    
    print_separator()
    print(f"Rolled {num_dice} die/dice:")
    print(f"Results: {DiceRoller.format_rolls(rolls)}")
    print(f"Total: {sum(rolls)}")
    print_separator()
    
    input("\nPress Enter to return to main menu...")


def battle_simulator_mode():
    """Simulate a full battle with predetermined troops."""
    clear_screen()
    print_header("BATTLE SIMULATOR")
    
    # Get input for attacking troops
    while True:
        try:
            attacking_troops = int(input("\nEnter number of attacking troops: "))
            if attacking_troops <= 0:
                print("Must have at least 1 attacking troop.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    # Get input for defending troops
    while True:
        try:
            defending_troops = int(input("Enter number of defending troops: "))
            if defending_troops <= 0:
                print("Must have at least 1 defending troop.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print("\nSimulating battle...")
    print_separator()
    
    # Run the battle simulation
    results = RiskGameRules.resolve_full_battle(attacking_troops, defending_troops)
    
    # Display results
    print(f"BATTLE RESULTS")
    print_separator()
    print(f"Initial Attackers: {results['initial_attackers']}")
    print(f"Initial Defenders: {results['initial_defenders']}")
    print(f"Total Rounds: {results['rounds']}")
    print()
    print(f"Attacker Casualties: {results['attacker_casualties']}")
    print(f"Defender Casualties: {results['defender_casualties']}")
    print_separator()
    print(f"WINNER: {results['winner'].upper()}")
    print(f"Attacker Remaining Troops: {results['attacker_remaining']}")
    print(f"Defender Remaining Troops: {results['defender_remaining']}")
    print_separator()
    
    input("\nPress Enter to return to main menu...")


def view_statistics_mode():
    """View roll statistics from logs."""
    clear_screen()
    print_header("ROLL STATISTICS")
    
    stats = RollStatistics.get_summary()
    
    if stats.get('total_rolls', 0) == 0:
        print("\nNo roll data available yet.")
        input("Press Enter to continue...")
        return
    
    print(f"\nTotal Rolls: {stats['total_rolls']}")
    print(f"Average Sum: {stats['average_sum']:.2f}")
    print()
    print(f"Battle Statistics:")
    battle_stats = stats['battle_stats']
    if battle_stats.get('total_battles', 0) > 0:
        print(f"  Total Battles: {battle_stats['total_battles']}")
        print(f"  Attacker Wins: {battle_stats['attacker_wins']} ({battle_stats['attacker_win_rate']:.1f}%)")
        print(f"  Defender Wins: {battle_stats['defender_wins']} ({battle_stats['defender_win_rate']:.1f}%)")
    else:
        print("  No battle data yet")
    
    print_separator()
    input("Press Enter to return to main menu...")


def view_visualizations_mode():
    """View data visualizations."""
    clear_screen()
    print_header("VISUALIZATIONS")
    
    print("\nVisualization Options:")
    print("1. Roll Distribution (All)")
    print("2. Roll Distribution (1 Die)")
    print("3. Roll Distribution (2 Dice)")
    print("4. Roll Distribution (3 Dice)")
    print("5. Battle Win Statistics")
    print("6. Attacker Win Probability Matrix (Monte Carlo)")
    print("7. Attacker Casualties Heatmap (Monte Carlo)")
    print("8. Back to Main Menu")
    print()
    
    choice = input("Select visualization (1-8): ").strip()
    
    if choice == "1":
        Visualizer.plot_roll_distribution()
    elif choice == "2":
        Visualizer.plot_roll_distribution(num_dice=1)
    elif choice == "3":
        Visualizer.plot_roll_distribution(num_dice=2)
    elif choice == "4":
        Visualizer.plot_roll_distribution(num_dice=3)
    elif choice == "5":
        Visualizer.plot_battle_win_statistics()
    elif choice == "6":
        Visualizer.plot_attacker_win_probability(max_troops=10)
    elif choice == "7":
        Visualizer.plot_attacker_losses(max_troops=10)
    elif choice == "8":
        return
    else:
        print("Invalid choice.")
    
    input("\nPress Enter to return to main menu...")


def main_menu():
    """Display the main menu and handle user selection."""
    while True:
        clear_screen()
        print_header("RISK DICE ROLLER SIMULATOR")
        
        print("\nMain Menu:")
        print("1. Single Roll")
        print("2. Battle Simulator")
        print("3. View Statistics")
        print("4. View Visualizations")
        print("5. Exit")
        print()
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            single_roll_mode()
        elif choice == "2":
            battle_simulator_mode()
        elif choice == "3":
            view_statistics_mode()
        elif choice == "4":
            view_visualizations_mode()
        elif choice == "5":
            clear_screen()
            print("Thanks for using Risk Dice Roller Simulator!")
            break
        else:
            print("Invalid choice. Please select 1-5.")
            input("Press Enter to continue...")


def main():
    """Main entry point."""
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
