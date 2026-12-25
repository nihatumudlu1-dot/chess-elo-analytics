# Chess Elo Analytics

A lightweight Python & C++ project for tracking chess rating progression (Elo system), visualizing match history, and evaluating board material.

## Features
- **Elo Rating Tracker (`src/elo_tracker.py`):** Reads match history from CSV, calculates expected score and updated rating using the standard Elo formula, and exports a progress chart (`elo_progress.png`).
- **Match Dataset (`data/matches.csv`):** Sample chess match log with dates, opponents, ratings, and results.
- **Board Evaluator (`cpp/eval_board.cpp`):** Fast C++ console tool that calculates material balance from a FEN-like board string.

## How to Run

### Python (Elo Tracker)
```bash
pip install -r requirements.txt
python src/elo_tracker.py
c++ material
g++ cpp/eval_board.cpp -o eval_board
./eval_board
