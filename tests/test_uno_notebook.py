import json
import random
import time
import unittest
from abc import ABC, abstractmethod
from collections import Counter, defaultdict
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


ROOT = Path(__file__).parents[1]
NOTEBOOK = ROOT / "uno.ipynb"
NOTEBOOK_DATA = json.loads(NOTEBOOK.read_text(encoding="utf-8-sig"))
NAMESPACE = {
    "Enum": Enum,
    "dataclass": dataclass,
    "List": List,
    "Tuple": Tuple,
    "Optional": Optional,
    "Dict": Dict,
    "Any": Any,
    "ABC": ABC,
    "abstractmethod": abstractmethod,
    "time": time,
    "random": random,
    "defaultdict": defaultdict,
}

for cell_index in (4, 6, 8, 10, 12, 14):
    source = "".join(NOTEBOOK_DATA["cells"][cell_index]["source"])
    exec(compile(source, f"uno.ipynb cell {cell_index}", "exec"), NAMESPACE)

Color = NAMESPACE["Color"]
Value = NAMESPACE["Value"]
Card = NAMESPACE["Card"]
GameState = NAMESPACE["GameState"]
UNOGame = NAMESPACE["UNOGame"]
MinimaxAgent = NAMESPACE["MinimaxAgent"]
GameManager = NAMESPACE["GameManager"]
RandomPlayer = NAMESPACE["RandomPlayer"]
GreedyPlayer = NAMESPACE["GreedyPlayer"]


class UnoGameTests(unittest.TestCase):
    def test_every_notebook_code_cell_compiles(self):
        for index, cell in enumerate(NOTEBOOK_DATA["cells"]):
            if cell["cell_type"] == "code":
                with self.subTest(cell=index):
                    compile("".join(cell["source"]), f"uno.ipynb cell {index}", "exec")

    def test_deck_has_standard_108_card_composition(self):
        game = UNOGame(2, [False, False])
        deck = game._create_deck()
        self.assertEqual(len(deck), 108)
        self.assertEqual(sum(card.color == Color.WILD for card in deck), 8)
        for color in (Color.RED, Color.YELLOW, Color.GREEN, Color.BLUE):
            colored = [card for card in deck if card.color == color]
            self.assertEqual(len(colored), 25)
            self.assertEqual(sum(card.value == Value.ZERO for card in colored), 1)
            for value in (Value.ONE, Value.TWO, Value.THREE, Value.FOUR, Value.FIVE,
                          Value.SIX, Value.SEVEN, Value.EIGHT, Value.NINE,
                          Value.SKIP, Value.REVERSE, Value.DRAW_TWO):
                self.assertEqual(sum(card.value == value for card in colored), 2)

    def test_initial_deal_and_opening_discard_are_valid(self):
        random.seed(7)
        game = UNOGame(4, [False] * 4)
        self.assertEqual([len(hand) for hand in game.player_hands], [7, 7, 7, 7])
        self.assertEqual(len(game.deck), 79)
        self.assertNotEqual(game.discard_pile[-1].color, Color.WILD)
        self.assertIn(game.discard_pile[-1].value, {
            Value.ZERO, Value.ONE, Value.TWO, Value.THREE, Value.FOUR,
            Value.FIVE, Value.SIX, Value.SEVEN, Value.EIGHT, Value.NINE,
        })

    def test_chosen_wild_color_limits_following_legal_moves(self):
        state = GameState(
            player_hands=[[Card(Color.RED, Value.TWO), Card(Color.BLUE, Value.THREE), Card(Color.WILD, Value.WILD)]],
            deck=[], discard_pile=[Card(Color.WILD, Value.WILD)], current_player=0,
            direction=1, drawn_cards=0, wild_color=Color.RED, turn_count=0,
        )
        moves = state.get_valid_moves(0)
        self.assertIn((Card(Color.RED, Value.TWO), None), moves)
        self.assertNotIn((Card(Color.BLUE, Value.THREE), None), moves)
        self.assertEqual(sum(card.color == Color.WILD for card, _ in moves), 4)

    def test_invalid_move_and_invalid_wild_color_are_rejected_without_mutation(self):
        game = UNOGame(2, [False, False])
        red_two = Card(Color.RED, Value.TWO)
        blue_four = Card(Color.BLUE, Value.FOUR)
        wild = Card(Color.WILD, Value.WILD)
        game.player_hands = [[red_two, blue_four, wild], [Card(Color.RED, Value.ONE)]]
        game.discard_pile = [Card(Color.RED, Value.SEVEN)]
        before = game.player_hands[0][:]

        with self.assertRaises(ValueError):
            game.play_card(0, blue_four)
        with self.assertRaises(ValueError):
            game.play_card(0, wild)
        self.assertEqual(game.player_hands[0], before)

        game.play_card(0, wild, Color.GREEN)
        self.assertEqual(game.wild_color, Color.GREEN)
        legal_moves = game.get_state().get_valid_moves(1)
        self.assertEqual(legal_moves, [])

    def test_draw_and_state_inputs_reject_invalid_values(self):
        game = UNOGame(2, [False, False])
        with self.assertRaises(ValueError):
            game.draw_card(2)
        with self.assertRaises(ValueError):
            game.draw_card(0, -1)
        with self.assertRaises(ValueError):
            game.get_state().get_valid_moves(-1)

        with self.assertRaises(ValueError):
            UNOGame(1, [False])
        with self.assertRaises(ValueError):
            UNOGame(2, [False])

    def test_minimax_returns_a_legal_fallback_when_time_budget_is_tiny(self):
        game = UNOGame(2, [True, False])
        game.player_hands = [[Card(Color.RED, Value.SKIP)], [Card(Color.BLUE, Value.TWO)]]
        game.discard_pile = [Card(Color.RED, Value.ONE)]
        agent = MinimaxAgent(0, max_time=1e-12)
        move = agent.get_best_move(game)
        self.assertIn(move, game.get_state().get_valid_moves(0))

    def test_random_versus_greedy_game_finishes_with_valid_summary(self):
        random.seed(11)
        result = GameManager().play_game(2, [RandomPlayer(0), GreedyPlayer(1)])
        self.assertIn(result["winner"], (0, 1))
        self.assertGreater(result["turns"], 0)
        self.assertLessEqual(result["turns"], 1001)
        self.assertEqual(len(result["scores"]), 2)

    def test_game_manager_validates_inputs_and_skipped_player_winner(self):
        manager = GameManager()
        with self.assertRaises(ValueError):
            manager.play_game(3, [])
        with self.assertRaises(ValueError):
            manager.run_benchmark(num_games=0, verbose=False)

        base_game = UNOGame
        skip = Card(Color.RED, Value.SKIP)

        class FixedSkipGame(base_game):
            def __init__(self, num_players, ai_players):
                self.num_players = 2
                self.ai_players = ai_players
                self.deck = []
                self.discard_pile = [Card(Color.RED, Value.ONE)]
                self.player_hands = [[skip], [Card(Color.BLUE, Value.ONE)]]
                self.scores = [0, 0]
                self.current_player = 0
                self.direction = 1
                self.drawn_cards = 0
                self.wild_color = None
                self.game_over = False
                self.winner = None
                self.turn_count = 0

        class PlaySkip:
            def get_move(self, game):
                return skip, None

        class NeverCalled:
            def get_move(self, game):
                raise AssertionError("the skipped player must not act")

        NAMESPACE["UNOGame"] = FixedSkipGame
        try:
            result = manager.play_game(2, [PlaySkip(), NeverCalled()])
        finally:
            NAMESPACE["UNOGame"] = base_game
        self.assertEqual(result["winner"], 0)

    def test_draw_penalty_skips_the_penalized_player(self):
        base_game = NAMESPACE["UNOGame"]
        draw_two = Card(Color.RED, Value.DRAW_TWO)
        winning_card = Card(Color.RED, Value.FIVE)

        class FixedPenaltyGame(base_game):
            def __init__(self, num_players, ai_players):
                self.num_players = 3
                self.ai_players = ai_players
                self.deck = [Card(Color.GREEN, Value.ONE), Card(Color.YELLOW, Value.TWO)]
                self.discard_pile = [Card(Color.RED, Value.ONE)]
                self.player_hands = [[draw_two, Card(Color.BLUE, Value.NINE)],
                                     [Card(Color.GREEN, Value.THREE)], [winning_card]]
                self.scores = [0, 0, 0]
                self.current_player = 0
                self.direction = 1
                self.drawn_cards = 0
                self.wild_color = None
                self.game_over = False
                self.winner = None
                self.turn_count = 0

        class DrawTwoPlayer:
            def get_move(self, game):
                return draw_two, None

        class PenalizedPlayer:
            calls = 0
            def get_move(self, game):
                self.calls += 1
                return None

        class WinnerPlayer:
            def get_move(self, game):
                return winning_card, None

        penalized = PenalizedPlayer()
        NAMESPACE["UNOGame"] = FixedPenaltyGame
        try:
            result = GameManager().play_game(3, [DrawTwoPlayer(), penalized, WinnerPlayer()])
        finally:
            NAMESPACE["UNOGame"] = base_game
        self.assertEqual(penalized.calls, 0)
        self.assertEqual(result["winner"], 2)


if __name__ == "__main__":
    unittest.main()
