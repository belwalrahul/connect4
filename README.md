# connect4

A classic connect4 game with a graph algorithm twist.

The board is a 6×6 directed graph. Edges between rows are added at random (controlled by a probability `p`), and a dropped piece travels down a random path of free nodes. A player wins with four of their pieces connected along the graph's edges.

## Files

- `final.py` — play in the terminal, with a suggested move and win probabilities each turn
- `no-gui.py` — simulate many random games and write stats (wins, moves, degree centrality, isolates) to `connect_four_results.csv`
- `connect.py` — Tkinter visualiser for a layered graph
- `test_game.py` — tests

## Run

```bash
pip install -r requirements.txt
python final.py        # play
python no-gui.py       # run the simulation
pytest                 # run the tests
```
