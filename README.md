# NBA Team Performance Dashboard

A Python-based data analyzer that connects to live NBA.com statistics to identify top-performing teams, analyze current standings, and surface interesting performance patterns.

## Features

- **Live NBA Data Integration**: Pulls current season standings directly from NBA.com
- **Team Performance Analysis**: Calculates win percentages and identifies best records
- **Statistical Insights**: Analyzes 90+ data points including streaks, conference records, and rankings
- **Professional Output**: Clean, formatted reports suitable for sharing
- **Error-Resistant**: Handles API data structure changes and provides debugging information

## Installation

### Prerequisites
- Python 3.7 or higher
- Virtual environment (recommended)

### Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/nba-dashboard.git
   cd nba-dashboard
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   source venv/bin/activate   # Mac/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the NBA analyzer:
```bash
python main.py
```

## Example Output

```
Found 30 NBA teams
First team data: {'id': 1610612737, 'full_name': 'Atlanta Hawks', 'abbreviation': 'ATL', ...}

Current standings (first 5 teams):
        TeamCity   TeamName Record  PlayoffRank
0      Cleveland  Cavaliers  64-18            1
1  Oklahoma City    Thunder  68-14            1
2         Boston    Celtics  61-21            2
3        Houston    Rockets  52-30            2
4    Los Angeles     Lakers  50-32            3

==================================================
PHASE 1 ANALYSIS: Interesting Findings
==================================================
Best Record: Oklahoma City Thunder
Record: 68-14 (82.9%)

Top 5 Team Win Percentages:
1. Cleveland Cavaliers: 64-18 (78.0%)
2. Oklahoma City Thunder: 68-14 (82.9%)
3. Boston Celtics: 61-21 (74.4%)
4. Houston Rockets: 52-30 (63.4%)
5. Los Angeles Lakers: 50-32 (61.0%)
```

## Technical Details

- **Data Source**: NBA.com official statistics via `nba_api` wrapper library
- **Data Processing**: Pandas for statistical analysis and data manipulation
- **API Handling**: Automatic error handling and data structure validation
- **Output Format**: Human-readable console output with formatted tables

### Dependencies
- `nba_api==1.10.0` - NBA.com API wrapper
- `pandas>=1.5.0` - Data analysis and manipulation

## Project Structure

```
nba_dashboard/
├── main.py              # Main analyzer script
├── requirements.txt     # Python dependencies
├── .gitignore          # Git exclusions
├── data/               # Future data storage
└── reports/            # Future report outputs
```

## Future Enhancements

### Phase 2 (Planned)
- Conference comparison analysis (East vs West performance)
- Hot/cold streak detection and trending
- Surprise team identification (over/under performers)
- Enhanced report formatting

### Phase 3 (Planned)
- Automated report generation
- Historical trend analysis
- Export capabilities (CSV, PDF)
- Time-based performance tracking

## Contributing

This is a learning project focused on API integration and data analysis skills. Feel free to fork and experiment!

## License

MIT License - Feel free to use this project for learning and development.

---

**Built with Python 3.12** | **Data from NBA.com** | **Last Updated: August 2025**