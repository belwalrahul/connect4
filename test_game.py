import importlib.util
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")


def _load(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).parent / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


final = _load("final", "final.py")
nogui = _load("nogui", "no-gui.py")


def test_cannot_drop_into_a_column_whose_top_is_taken():
    for game in (final, nogui):
        random.seed(1)
        G = game.initialize_board()
        G.nodes[(0, 2)]["piece"] = "R"
        assert game.drop_piece(G, 2, "B") is None
        assert G.nodes[(0, 2)]["piece"] == "R"  # not overwritten


def test_drop_places_exactly_one_piece():
    random.seed(2)
    G = final.initialize_board()
    final.drop_piece(G, 0, "R")
    assert sum(1 for n in G.nodes if G.nodes[n]["piece"] == "R") == 1


def test_simulated_games_always_finish():
    for seed in range(20):
        random.seed(seed)
        winner, moves, _, _ = nogui.simulate_single_game_with_centrality(0.3)
        assert winner in ("R", "B", "Tie")
        assert moves <= 36


def test_initialize_board_has_default_p_value():
    G = nogui.initialize_board()
    assert G.number_of_nodes() == 36
