from bellman_ford import bellman_ford_dp_2d
from bellman_ford import bellman_ford

g = {  # s -> x -> y -> z -> t 顺序遍历松弛
    "s": {"x": 1},  # w(s,x) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "y": {"z": 1},  # w(y,z) = 1
    "z": {"t": 1},  # w(z,t) = 1
    "t": {},
}

print("顺序遍历松弛 使用上一轮的d")
_, _ = bellman_ford_dp_2d(g, verbose=True)
# --------------------------------------------------
# 顺序遍历松弛 使用上一轮的d
# 0 {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 1 {'s': 0, 'x':   1, 'y': inf, 'z': inf, 't': inf}
# 2 {'s': 0, 'x':   1, 'y':   2, 'z': inf, 't': inf}
# 3 {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't': inf}
# 4 {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   4}

print("顺序遍历松弛 使用即时的d")
bellman_ford(g, verbose=True)
# --------------------------------------------------
# 顺序遍历松弛 使用即时的d
# 0 {'s': 0, 'x': inf, 'y': inf, 'z': inf, 't': inf}
# 1 {'s': 0, 'x':   1, 'y':   2, 'z':   3, 't':   4}

g = {  # s -> x -> y -> z -> t 逆序遍历松弛
    "t": {},
    "z": {"t": 1},  # w(z,t) = 1
    "y": {"z": 1},  # w(y,z) = 1
    "x": {"y": 1},  # w(x,y) = 1
    "s": {"x": 1},  # w(s,x) = 1
}

print("逆序遍历松弛 使用上一轮的d")
bellman_ford_dp_2d(g, verbose=True)
# --------------------------------------------------
# 逆序遍历松弛 使用上一轮的d
# 0 {'t': inf, 'z': inf, 'y': inf, 'x': inf, 's': 0}
# 1 {'t': inf, 'z': inf, 'y': inf, 'x':   1, 's': 0}
# 2 {'t': inf, 'z': inf, 'y':   2, 'x':   1, 's': 0}
# 3 {'t': inf, 'z':   3, 'y':   2, 'x':   1, 's': 0}
# 4 {'t':   4, 'z':   3, 'y':   2, 'x':   1, 's': 0}

print("逆序遍历松弛 使用即时的d")
bellman_ford(g, verbose=True)
# --------------------------------------------------
# 逆序遍历松弛 使用即时的d
# 0 {'t': inf, 'z': inf, 'y': inf, 'x': inf, 's': 0}
# 1 {'t': inf, 'z': inf, 'y': inf, 'x':   1, 's': 0}
# 2 {'t': inf, 'z': inf, 'y':   2, 'x':   1, 's': 0}
# 3 {'t': inf, 'z':   3, 'y':   2, 'x':   1, 's': 0}
# 4 {'t':   4, 'z':   3, 'y':   2, 'x':   1, 's': 0}
