# UNO with Minimax and Alpha-Beta Pruning

## What it is

A Python and Jupyter implementation of UNO with random, greedy, worst-move, and minimax players. The minimax agent uses alpha-beta pruning and iterative deepening, with a time limit and six evaluation heuristics.

## Problem

This project demonstrates adversarial search in a turn-based game and compares how search time and heuristic weights affect play against different opponents.

## Features

- Standard 108-card deck, hands, discard recycling, wild-color selection, and special cards.
- Legal-move checks, draw penalties, skip and reverse turn handling, and scoring.
- Minimax search with alpha-beta pruning, iterative deepening, and a configurable time budget.
- Six evaluation heuristics for hand size, one-card status, color diversity, special cards, opponent pressure, and high-value cards.
- A benchmark against Random, Greedy, Worst, and Expert minimax opponents, with win-rate, node, and depth charts.

## How it works

The notebook defines cards and game state, implements the game engine, adds heuristic evaluation and minimax, then runs a multi-configuration benchmark and an AI-versus-Greedy demo. The benchmark results are generated simulations, not measured results from real players. The minimax search uses the full simulated hand state, so it has access to information that players would not know in a real UNO game.

## Stack

- Python 3.10+
- Jupyter Notebook
- `matplotlib` and `numpy` for benchmark charts
- Python standard-library `unittest` for core logic tests

## Structure

- `uno.ipynb` — game engine, players, minimax, benchmark, charts, and demo
- `tests/test_uno_notebook.py` — tests that load the actual game classes from the notebook without running benchmark or chart cells

## Setup

Create and activate a virtual environment, then install plotting dependencies from PyPI:

```sh
python -m venv .venv
.venv/Scripts/activate
python -m pip install matplotlib numpy
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Open `uno.ipynb` in Jupyter or Google Colab and run cells in order. The benchmark cell runs 40 games with the default settings and may take several minutes. Run the tests separately to check the core logic without running the benchmark.

## Usage

The final notebook section runs a quick AI-versus-Greedy game. To run a smaller or larger benchmark, change `manager.run_benchmark(num_games=2, verbose=False)` in the benchmark cell. Each game uses time-limited minimax searches; benchmark results vary because the deck and opponents are randomized.

## Tests

Run from the repository root:

```sh
python -m unittest discover -s tests -v
```

Tests check all notebook code-cell syntax, deck composition, dealing, wild-color rules, invalid moves and inputs, minimax fallback legality, skip winner attribution, draw-penalty turn handling, and benchmark argument validation. Tests use only the Python standard library and do not run the long benchmark or render charts.

## Synthetic data and simulations

The deck, hands, players, and benchmark games are generated simulations. No real player data or external service is used. The tests seed randomness only for the initial-deal check and make no claims about agent strength or benchmark outcomes.

## Limitations

- This is an educational rules implementation rather than a tournament-certified UNO simulator. It does not implement UNO-call penalties, Wild Draw Four challenge rules, or draw-card stacking.
- When a player has no legal move, drawing ends that turn; the implementation does not allow playing a newly drawn card immediately.
- The minimax agent receives the simulated hands of all players, unlike a real player with hidden cards.
- Games stop after 1,000 turns and assign the win to the player with the fewest remaining cards.
- The notebook benchmark is randomized and can take several minutes; it was not run as part of the local unit tests.

## Next steps

- Add a human-versus-AI interface that hides opponents' hands.
- Add UNO-call and Wild Draw Four challenge rules.
- Make benchmark seed, game count, and search budget configurable in one cell.
- Record repeated-run distributions before drawing conclusions about heuristic performance.
