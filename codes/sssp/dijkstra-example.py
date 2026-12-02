from dijkstra import dijkstra
from restore_path import restore_path

Numeric = int | float

g1: dict[str, dict[str, Numeric]] = {
    "s": {"t": 10, "y": 5},
    "t": {"x": 1, "y": 2},
    "y": {"t": 3, "z": 2, "x": 9},
    "z": {"s": 7, "x": 6},
    "x": {"z": 4},
}
dist, pred = dijkstra(g1)
for t in g1:
    path = restore_path(pred, t)
    print(f"{t}: {dist[t]:>1}, {path}")
# --------------------------------------
# 第1轮: (s,0)出堆
#   松弛边(s,t): inf -> 10, (t,10)入堆
#   松弛边(s,y): inf -> 5, (y,5)入堆
# 第2轮: (y,5)出堆
#   松弛边(y,t): 10 -> 8, (t,8)入堆
#   松弛边(y,z): inf -> 7, (z,7)入堆
#   松弛边(y,x): inf -> 14, (x,14)入堆
# 第3轮: (z,7)出堆
#   松弛边(z,x): 14 -> 13, (x,13)入堆
# 第4轮: (t,8)出堆
#   松弛边(t,x): 13 -> 9, (x,9)入堆
# 第5轮: (x,9)出堆
# 第6轮: (t,10)出堆, 过期值, 丢弃
# 第7轮: (x,13)出堆, 过期值, 丢弃
# 第8轮: (x,14)出堆, 过期值, 丢弃
# s: 0, s
# t: 8, s -> y -> t
# y: 5, s -> y
# z: 7, s -> y -> z
# x: 9, s -> y -> t -> x

# 下图为Bellman-Ford例子中的图
g2: dict[str, dict[str, Numeric]] = {
    "s": {"t": 6, "y": 7},
    "t": {"x": 5, "z": -4, "y": 8},
    "y": {"z": 9, "x": -3},
    "z": {"x": 7, "s": 2},
    "x": {"t": -2},
}
dist, pred = dijkstra(g2)
for t in g2:
    path = restore_path(pred, t)
    print(f"{t}: {dist[t]:>2}, {path}")
# --------------------------------------
# 第1轮: (s,0)出堆
#   松弛边(s,t): inf -> 6, (t,6)入堆
#   松弛边(s,y): inf -> 7, (y,7)入堆
# 第2轮: (t,6)出堆
#   松弛边(t,x): inf -> 11, (x,11)入堆
#   松弛边(t,z): inf -> 2, (z,2)入堆
# 第3轮: (z,2)出堆
#   松弛边(z,x): 11 -> 9, (x,9)入堆
# 第4轮: (y,7)出堆
#   松弛边(y,x): 9 -> 4, (x,4)入堆
# 第5轮: (x,4)出堆
#   松弛边(x,t): 6 -> 2, (t,2)入堆
# 第6轮: (t,2)出堆
#   松弛边(t,z): 2 -> -2, (z,-2)入堆
# 第7轮: (z,-2)出堆
# 第8轮: (x,9)出堆, 过期值, 丢弃
# 第9轮: (x,11)出堆, 过期值, 丢弃
# s:  0, s
# t:  2, s -> y -> x -> t
# y:  7, s -> y
# z: -2, s -> y -> x -> t -> z
# x:  4, s -> y -> x
