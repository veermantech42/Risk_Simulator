# Risk Dice Roller Simulator

A comprehensive Python-based command-line application for simulating Risk board game dice rolls, battles, and statistical analysis with Monte Carlo simulations and data visualization.

## Features

### Core Features
- **Single Roll Mode**: Quickly simulate rolling 1-3 dice with instant results
- **Battle Simulator**: Simulate full battles between attacking and defending armies with automatic casualty calculation
- **Detailed Battle Results**: View battle winner and remaining troops for each side

### Advanced Features
- **Roll Logging**: All dice rolls and battles are automatically logged to CSV files for historical analysis
- **Statistics Module**: Calculate probability distributions from historical roll data
- **Monte Carlo Simulation**: Simulate all possible battle combinations (up to 20 troops per side) with 1000+ simulations per combination
- **Data Visualization**: Generate publication-quality charts and heatmaps showing win probabilities and casualty projections

## Project Structure

```
risk-simulator/
├── main.py                      # Entry point with menu system
│
├── core/                        # Core game logic
│   ├── __init__.py             # Package initialization
│   ├── dice_roller.py          # Dice rolling mechanics and logging
│   └── game_rules.py           # Risk game battle rules and simulation
│
├── analysis/                    # Data analysis and visualization
│   ├── __init__.py             # Package initialization
│   ├── roll_logger.py          # CSV logging for rolls and battles
│   ├── roll_statistics.py      # Statistical analysis of roll data
│   ├── monte_carlo.py          # Monte Carlo battle simulations
│   └── visualization.py        # Chart and heatmap generation
│
├── roll_logs/                   # Auto-generated log files (created on first run)
│   ├── rolls_history.csv       # Historical record of all dice rolls
│   └── battles_history.csv     # Historical record of all battles
│
├── README.md                    # This file
└── .github/
    └── copilot-instructions.md # Project specifications
```

## How to Run

### System Requirements
- Python 3.8 or higher
- (Optional) matplotlib for data visualization: `pip install matplotlib`

### Running the Simulator
1. Navigate to the project directory
2. Run the main program:
   ```bash
   python main.py
   ```

3. A menu will appear with the following options:
   - **1. Single Roll**: Roll 1-3 dice and see results immediately
   - **2. Battle Simulator**: Simulate battles with custom troop counts
   - **3. View Statistics**: Analyze collected roll data (requires previous rolls/battles)
   - **4. View Visualizations**: Display charts and heatmaps (requires matplotlib and data)
   - **5. Exit**: Close the program

## Game Mechanics

### Dice Rules
The following rules from the board game Risk are implemented:

**Attacker Dice**:
- 1 troop = 1 die
- 2 troops = 2 dice
- 3+ troops = 3 dice

**Defender Dice**:
- 1 troop = 1 die
- 2+ troops = 2 dice

### Combat Resolution
- Highest attacker die vs. highest defender die
- If applicable, next highest dice are compared
- **Ties go to the defender** (attacker losses increase)
- Each comparison results in one casualty
- Battle continues until one side has zero troops

## Features Explained

### Roll Logging
- Every dice roll is automatically logged to `roll_logs/rolls_history.csv`
- Every completed battle is logged to `roll_logs/battles_history.csv`
- Logs include timestamps, dice values, and outcomes
- Completely automatic—no user action required

### Statistics Module
View statistical summaries including:
- Total number of rolls performed
- Average sum of values per roll
- Win rates for attackers vs. defenders across all battles
- Distribution analysis of dice outcomes

### Monte Carlo Simulation
Generates realistic probability matrices by:
- Testing all troop combinations from 1-20 troops
- Running 100-1000 simulations per combination
- Calculating attacker win probability for each scenario
- Providing average casualty projections
- Takes 1-5 minutes depending on simulation parameters

### Visualizations
Creates publication-quality charts showing:
- **Roll Distribution Charts**: Histogram of dice roll sums
- **Battle Win Statistics**: Pie chart of historical battle outcomes
- **Attacker Win Probability Heatmap**: Shows win % for each troop combination
- **Attacker Casualties Heatmap**: Shows average losses for each scenario
- All charts can be displayed or saved as PNG files

## Example Usage

### Example 1: Quick Single Roll
```
Menu > 1 (Single Roll)
> Enter: 3 dice
Result: Rolled 3, 5, 2 = Total 10
```

### Example 2: Battle Simulation
```
Menu > 2 (Battle Simulator)
> Attacking troops: 5
> Defending troops: 4
Result: Attacker wins with 2 troops remaining, defender completely eliminated
```

### Example 3: View Statistics (after multiple battles)
```
Menu > 3 (View Statistics)
Total Rolls: 150
Average Sum: 10.5
Battle Statistics:
  Total Battles: 8
  Attacker Wins: 5 (62.5%)
  Defender Wins: 3 (37.5%)
```

### Example 4: Monte Carlo Analysis
```
Menu > 4 (Visualizations) > 6 (Attacker Win Probability)
Generates a 20x20 heatmap showing:
- Green cells: High attacker advantage
- Red cells: High defender advantage
- Yellow cells: Roughly even odds
```

## Data Files

### Generated Files
The program automatically creates a `roll_logs/` directory with:

**rolls_history.csv** columns:
- timestamp: When the roll occurred
- num_dice: Number of dice rolled (1-3)
- rolls: Comma-separated die values
- sum: Total of all dice
- roll_type: "single" or "battle"

**battles_history.csv** columns:
- timestamp: When the battle occurred
- initial_attackers: Starting attacker troops
- initial_defenders: Starting defender troops
- attacker_remaining: Troops left after battle
- defender_remaining: Troops left after battle
- attacker_casualties: Total losses
- defender_casualties: Total losses
- rounds: Number of combat rounds
- winner: "Attacker" or "Defender"

## Dependencies

### Required
- Python 3.8+
- Standard library only (no external packages required)

### Optional
- **matplotlib** (for visualizations): `pip install matplotlib`

## Technical Details

### Architecture
- **Core package**: Independent game logic without dependencies
- **Analysis package**: All analysis, logging, and visualization tools
- **Modular design**: Each component can be used independently
- **Logging integration**: Transparent automatic logging in DiceRoller class
- **Monte Carlo consistency**: Uses the same battle engine for simulations as interactive mode

### Performance Notes
- Single rolls: Instant
- Battle simulations: < 1 second per battle
- Monte Carlo (10x10 grid): ~30 seconds
- Monte Carlo (20x20 grid): ~5 minutes
- Visualization generation: 1-30 seconds depending on complexity

## Future Enhancements
Potential additions for future versions:
- Save/load battle histories
- Custom dice rules variants
- Real-time visualization during battles
- Additional visualization types (3D surface plots, etc.)
- Configuration file for custom settings
- Web-based interface

## License

This project simulates game mechanics from Risk, a classic board game by Hasbro.

## Support

For issues or questions:
1. Check that Python 3.8+ is installed
2. For visualizations, ensure matplotlib is installed: `pip install matplotlib`
3. Check that the `roll_logs/` directory is readable/writable
4. Review the generated CSV files in `roll_logs/` for stored data

