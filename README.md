# UNO — AI agent with Minimax and alpha-beta pruning

Complete implementation of the **UNO** card game in Python with an intelligent agent
that decides its moves using **Minimax with alpha-beta pruning and Iterative Deepening Search (IDS)**.

*Introduction to Artificial Intelligence* project (ITLA).

## Contents

- **Complete UNO game**: official 108-card deck, special cards
  (Skip, Reverse, +2, Wild, +4), discard-pile recycling and a scoring system.
- **Minimax agent**: adversarial search with alpha-beta pruning, configurable
  time limit and iterative deepening.
- **6 evaluation heuristics**: cards left, UNO state, color diversity,
  special cards, opponent pressure and high-card value.
- **Benchmarking**: the agent faces 4 opponent types (Random, Greedy,
  Worst and another expert AI) with different heuristic and time configurations.
- **Visualizations**: win-rate, expanded-nodes and tree-depth charts with matplotlib.

## How to run it

Open [`uno.ipynb`](uno.ipynb) in Jupyter or Google Colab and run the cells in order.
The last section runs the full benchmark and a demo AI vs Greedy match.

Dependencies: `matplotlib`, `numpy` (preinstalled on Colab).
