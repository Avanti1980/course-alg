from bellman_ford import bellman_ford_dp_1d
from bellman_ford import bellman_ford

Numeric = int | float

g: dict[str, dict[str, Numeric]] = {  # s -> x -> y -> z -> t 顺序遍历松弛
    "s": {"x": 1},  # w(s,x) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "y": {"z": 1},  # w(y,z) = 1
    "z": {"t": 1},  # w(z,t) = 1
    "t": {},
}

print("顺序遍历松弛 使用上一轮的d")
bellman_ford_dp_1d(g)
# --------------------------------------------------
# 顺序遍历松弛 使用上一轮的d
# 第0轮: {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 第1轮: {'s': 0, 'x':   1, 'y': inf, 'z': inf, 't': inf}
# 第2轮: {'s': 0, 'x':   1, 'y':   2, 'z': inf, 't': inf}
# 第3轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't': inf}
# 第4轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   4}

print("顺序遍历松弛 使用即时的d")
bellman_ford(g)
# --------------------------------------------------
# 顺序遍历松弛 使用即时的d
# 第0轮: {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 第1轮: {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   4}

g: dict[str, dict[str, Numeric]] = {  # s -> x -> y -> z -> t 逆序遍历松弛
    "t": {},
    "z": {"t": 1},  # w(z,t) = 1
    "y": {"z": 1},  # w(y,z) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "s": {"x": 1},  # w(s,x) = 1
}

print("逆序遍历松弛 使用上一轮的d")
bellman_ford_dp_1d(g)
# --------------------------------------------------
# 逆序遍历松弛 使用上一轮的d
# 第0轮: {'t': inf, 'z': inf, 'y': inf, 'x': inf, 's': 0}
# 第1轮: {'t': inf, 'z': inf, 'y': inf, 'x':   1, 's': 0}
# 第2轮: {'t': inf, 'z': inf, 'y':   2, 'x':   1, 's': 0}
# 第3轮: {'t': inf, 'z':   3, 'y':   2, 'x':   1, 's': 0}
# 第4轮: {'t':   4, 'z':   3, 'y':   2, 'x':   1, 's': 0}

print("逆序遍历松弛 使用即时的d")
bellman_ford(g)
# --------------------------------------------------
# 逆序遍历松弛 使用即时的d
# 第0轮: {'t': inf, 'z': inf, 'y': inf, 'x': inf, 's': 0}
# 第1轮: {'t': inf, 'z': inf, 'y': inf, 'x':   1, 's': 0}
# 第2轮: {'t': inf, 'z': inf, 'y':   2, 'x':   1, 's': 0}
# 第3轮: {'t': inf, 'z':   3, 'y':   2, 'x':   1, 's': 0}
# 第4轮: {'t':   4, 'z':   3, 'y':   2, 'x':   1, 's': 0}

