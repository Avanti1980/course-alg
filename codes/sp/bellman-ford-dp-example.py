from bellman_ford import bellman_ford_dp_2d

Numeric = int | float

g: dict[str, dict[str, Numeric]] = {  # s -> x -> y -> z -> t
    "s": {"x": 1},  # w(s,x) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "y": {"z": 1},  # w(y,z) = 1
    "z": {"t": 1},  # w(z,t) = 1
    "t": {},
}
bellman_ford_dp_2d(g)
# --------------------------------------------------
# 第0轮: {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 第1轮: {'s': 0, 'x':   1, 'y': inf, 'z': inf, 't': inf}
# 第2轮: {'s': 0, 'x':   1, 'y':   2, 'z': inf, 't': inf}
# 第3轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't': inf}
# 第4轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   4}

g: dict[str, dict[str, Numeric]] = {  # s -> x -> y -> {z, t}
    "s": {"x": 1},  # w(s,x) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "y": {"z": 1, "t": 1},  # w(y,z) = 1, w(y,t) = 1
    "z": {},
    "t": {},
}
bellman_ford_dp_2d(g)
# --------------------------------------------------
# 第0轮: {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 第1轮: {'s': 0, 'x':   1, 'y': inf, 'z': inf, 't': inf}
# 第2轮: {'s': 0, 'x':   1, 'y':   2, 'z': inf, 't': inf}
# 第3轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   3}
# 第4轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   3}

g: dict[str, dict[str, Numeric]] = {  # s -> {x, y}, y -> {z, t}
    "s": {"x": 1, "y": 1},  # w(s,x) = 1, w(s,y) = 1
    "x": {},
    "y": {"z": 1, "t": 1},  # w(y,z) = 1, w(y,t) = 1
    "z": {},
    "t": {},
}
bellman_ford_dp_2d(g)
# --------------------------------------------------
# 第0轮: {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 第1轮: {'s': 0, 'x':   1, 'y':   1, 'z': inf, 't': inf}
# 第2轮: {'s': 0, 'x':   1, 'y':   1, 'z':   2, 't':   2}
# 第3轮: {'s': 0, 'x':   1, 'y':   1, 'z':   2, 't':   2}
# 第4轮: {'s': 0, 'x':   1, 'y':   1, 'z':   2, 't':   2}
