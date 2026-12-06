import copy
from bellman_ford import bellman_ford, has_negative_cycle_1d
from dijkstra import dijkstra_no_negative
from restore_path import restore_path

Numeric = int | float


def johnson(
    g: dict[str, dict[str, Numeric]],
) -> tuple[dict[str, dict[str, Numeric]], dict[str, dict[str, str]]]:
    """全结点对Johnson算法"""
    g2 = copy.deepcopy(g)  # 由于要重新赋权 复制避免污染原图
    nodes = list(g2.keys())  # 图中所有结点

    s = "__johnson_source__"
    while s in g2:  # 避免与已有结点名冲突
        s += "_"
    g2[s] = {v: 0 for v in nodes}  # 添加新源点和边

    h, _ = bellman_ford(g2, s, verbose=False)  # 运行Bellman-Ford算法
    if has_negative_cycle_1d(g2, h):
        raise ValueError("图中存在负权环, Johnson算法不适用")

    for u in nodes:
        for v in g[u]:
            g2[u][v] += h[u] - h[v]  # 根据h重新给边赋权
    del g2[s]

    dist, pred = {}, {}
    for u in nodes:
        # 以每个结点为源点运行Dijkstra算法
        du, pu = dijkstra_no_negative(g2, u, verbose=False)
        du.pop(s, None)  # 去掉u到s的最短路径长度
        pu.pop(s, None)  # 去掉u到s的最短路径的前驱
        dist[u], pred[u] = du, pu

    for u in nodes:
        du = dist[u]
        for v in du:
            du[v] += h[v] - h[u]  # 还原原始权重下的距离

    return dist, pred


g: dict[str, dict[str, Numeric]] = {
    "1": {"2": 3, "3": 8, "5": -4},
    "2": {"4": 1, "5": 7},
    "3": {"2": 4},
    "4": {"1": 2, "3": -5},
    "5": {"4": 6},
}


dist, pred = johnson(g)
for u, u_sp in dist.items():
    print("*********************************************")
    print(u, u_sp)
    for v in u_sp:
        path = restore_path(pred[u], v)
        print(f"{v}: {u_sp[v]:>2}, {path}")
# ------------------------------
# *********************************************
# 1 {'1': 0, '2': 1, '3': -3, '4': 2, '5': -4}
# 1:  0, None
# 2:  1, 1 -> 5 -> 4 -> 3 -> 2
# 3: -3, 1 -> 5 -> 4 -> 3
# 4:  2, 1 -> 5 -> 4
# 5: -4, 1 -> 5
# *********************************************
# 2 {'1': 3, '2': 0, '3': -4, '4': 1, '5': -1}
# 1:  3, 2 -> 4 -> 1
# 2:  0, None
# 3: -4, 2 -> 4 -> 3
# 4:  1, 2 -> 4
# 5: -1, 2 -> 4 -> 1 -> 5
# *********************************************
# 3 {'1': 7, '2': 4, '3': 0, '4': 5, '5': 3}
# 1:  7, 3 -> 2 -> 4 -> 1
# 2:  4, 3 -> 2
# 3:  0, None
# 4:  5, 3 -> 2 -> 4
# 5:  3, 3 -> 2 -> 4 -> 1 -> 5
# *********************************************
# 4 {'1': 2, '2': -1, '3': -5, '4': 0, '5': -2}
# 1:  2, 4 -> 1
# 2: -1, 4 -> 3 -> 2
# 3: -5, 4 -> 3
# 4:  0, None
# 5: -2, 4 -> 1 -> 5
# *********************************************
# 5 {'1': 8, '2': 5, '3': 1, '4': 6, '5': 0}
# 1:  8, 5 -> 4 -> 1
# 2:  5, 5 -> 4 -> 3 -> 2
# 3:  1, 5 -> 4 -> 3
# 4:  6, 5 -> 4
# 5:  0, None
