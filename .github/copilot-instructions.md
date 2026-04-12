# Risk Dice Roller Simulator

## Project Overview
A comprehensive Python-based simulation program for Risk board game dice rolls. Allows users to:
- Simulate single dice rolls for combat scenarios
- Simulate full battles with predetermined attacking and defending troops
- View detailed results including winner and remaining troops
- Analyze historical roll data with automatically saved logs
- Calculate probability distributions from roll history
- Run Monte Carlo simulations for all troop combinations up to 20
- Visualize complex battle probability data with charts and heatmaps

## Project Requirements
- **Language:** Python 3.8+
- **Type:** Interactive command-line application with data analysis
- **Dependencies:** None required (matplotlib optional for visualizations)
- **Architecture:** Modular package structure with core game logic and analysis tools

## Project Structure
```
risk-simulator/
├── main.py                      # Entry point with menu system
├── core/                        # Core game logic package
│   ├── __init__.py
│   ├── dice_roller.py          # Dice rolling and logging
│   └── game_rules.py           # Risk game rules and battle resolution
├── analysis/                    # Analysis tools package
│   ├── __init__.py
│   ├── roll_logger.py          # CSV logging for rolls/battles
│   ├── roll_statistics.py      # Statistical analysis
│   ├── monte_carlo.py          # Monte Carlo simulations (1-20 troops)
│   └── visualization.py        # Charts and heatmaps
├── roll_logs/                   # Auto-generated CSV logs
│   ├── rolls_history.csv       # All dice rolls with timestamps
│   └── battles_history.csv     # All battles with outcomes
├── README.md                    # Complete documentation
└── .github/
    └── copilot-instructions.md # This file
```

## Key Features
1. **Single Roll Mode:** Quickly simulate a single dice roll (1-3 dice)
2. **Battle Simulator:** Full battles with:
   - Number of attacking troops
   - Number of defending troops
   - Automatic dice determination based on troop counts
3. **Results Display:**
   - Battle winner (Attacker or Defender)
   - Casualties for each side
   - Remaining troops for both parties
4. **Roll Logging:**
   - Automatic CSV logging of all rolls
   - Automatic CSV logging of all battles
   - Timestamp tracking for temporal analysis
5. **Statistical Analysis:**
   - Distribution analysis of rolls
   - Win rate calculation from historical data
   - Probability statistics by dice count
6. **Monte Carlo Simulation:**
   - All troop combinations 1-20
   - Configurable simulations per combination
   - Win probability matrices
   - Average casualty projections
7. **Data Visualization:**
   - Roll distribution charts (all/by dice count)
   - Battle win statistics pie chart
   - Attacker win probability heatmap
   - Attacker casualties heatmap

## Development Progress
- [x] Create project structure with core and analysis packages
- [x] Implement core game logic (dice rolling, battle rules)
- [x] Build menu interface with multiple modes
- [x] Add automatic roll and battle logging
- [x] Implement statistics module with distribution analysis
- [x] Create Monte Carlo simulation engine
- [x] Build visualization tools with matplotlib integration
- [x] Organize code into logical packages
- [x] Complete comprehensive documentation
- [ ] (Future) Web-based interface
- [ ] (Future) Additional visualization types
- [ ] (Future) Configuration files for custom rules

## Code Organization Notes

### Core Package (`core/`)
- **dice_roller.py**: Handles random die rolls with optional logging
- **game_rules.py**: Implements Risk battle mechanics and simulation engine
- Independent from analysis tools
- Can be imported and used standalone

### Analysis Package (`analysis/`)
- **roll_logger.py**: CSV-based logging system for persistence
- **roll_statistics.py**: Statistical analysis of logged data
- **monte_carlo.py**: Batch simulation engine for probability analysis
- **visualization.py**: Matplotlib-based charting and heatmaps
- All depend on logged data from core package

### Main Entry Point (`main.py`)
- Menu-driven user interface
- Imports from both packages
- Handles user interactions and display

## Import Structure
- `main.py` imports from `core` and `analysis` packages
- Internal modules use relative imports
- Designed for easy extension

## Technologies
- **Language**: Python 3.8+
- **Standard Library**: csv, os, datetime, random, collections
- **Optional**: matplotlib (for visualizations)

## Testing & Validation
- Roll logging automatically tested during rolls
- Battle simulation verified against Risk rules
- Statistics module tested with known distributions
- Visualization error handling included for missing matplotlib

