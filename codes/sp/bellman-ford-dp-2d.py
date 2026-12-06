from bellman_ford import bellman_ford_dp_2d
from bellman_ford import has_negative_cycle_2d
from restore_path import restore_path

Numeric = int | float

g: dict[str, dict[str, Numeric]] = {
    "s": {"t": 6, "y": 7},
    "t": {"x": 5, "z": -4, "y": 8},
    "y": {"z": 9, "x": -3},
    "z": {"x": 7, "s": 2},
    "x": {"t": -2},
}
dist, pred = bellman_ford_dp_2d(g)
# --------------------------------------------------
# 第0轮: {'s': 0, 't': inf, 'y': inf, 'z': inf, 'x': inf}
# 第1轮: {'s': 0, 't':   6, 'y':   7, 'z': inf, 'x': inf}
# 第2轮: {'s': 0, 't':   6, 'y':   7, 'z':   2, 'x':   4}
# 第3轮: {'s': 0, 't':   2, 'y':   7, 'z':   2, 'x':   4}
# 第4轮: {'s': 0, 't':   2, 'y':   7, 'z':  -2, 'x':   4}

if not has_negative_cycle_2d(g, dist):
    for t in g:
        path = restore_path(pred, t)
        print(f"{t}: {dist[-1][t]:>2}, {path}")
# --------------------------------------------------
# s:  0, s
# t:  2, s -> y -> x -> t
# y:  7, s -> y
# z: -2, s -> y -> x -> t -> z
# x:  4, s -> y -> x
