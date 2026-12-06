from bellman_ford import bellman_ford, has_negative_cycle_1d
from dijkstra import dijkstra_no_negative
from restore_path import restore_path

Numeric = int | float


def johnson(
    g: dict[str, dict[str, Numeric]],
) -> tuple[dict[str, dict[str, Numeric]], dict[str, dict[str, str]]]:
    """全结点对Johnson算法"""

    g["0"] = {v: 0 for v in g}  # 添加结点0
    h, _ = bellman_ford(g, "0", verbose=False)  # 以0为源点运行Bellman-Ford算法
    if has_negative_cycle_1d(g, h):
        raise ValueError("图中存在负环")

    for u in g:
        for v in g[u]:
            g[u][v] += h[u] - h[v]  # 根据h重新给边赋权
    del g["0"]  # 删掉源点0

    dist, pred = {}, {}
    for u in g:  # 以每个结点为源点运行Dijkstra算法
        dist[u], pred[u] = dijkstra_no_negative(g, u, verbose=False)

    for u in g:
        for v in dist[u]:
            dist[u][v] += h[v] - h[u]  # 恢复原权重下的最短路径长度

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
    print(f"****结点{u}到其它点的最短路径****")
    for v in u_sp:
        path = restore_path(pred[u], v, u)
        print(f"{v}: {u_sp[v]:>2}, {path}")
# ****结点1到其它点的最短路径****
# 1:  0, 1
# 2:  1, 1 -> 5 -> 4 -> 3 -> 2
# 3: -3, 1 -> 5 -> 4 -> 3
# 4:  2, 1 -> 5 -> 4
# 5: -4, 1 -> 5
# ****结点2到其它点的最短路径****
# 1:  3, 2 -> 4 -> 1
# 2:  0, 2
# 3: -4, 2 -> 4 -> 3
# 4:  1, 2 -> 4
# 5: -1, 2 -> 4 -> 1 -> 5
# ****结点3到其它点的最短路径****
# 1:  7, 3 -> 2 -> 4 -> 1
# 2:  4, 3 -> 2
# 3:  0, 3
# 4:  5, 3 -> 2 -> 4
# 5:  3, 3 -> 2 -> 4 -> 1 -> 5
# ****结点4到其它点的最短路径****
# 1:  2, 4 -> 1
# 2: -1, 4 -> 3 -> 2
# 3: -5, 4 -> 3
# 4:  0, 4
# 5: -2, 4 -> 1 -> 5
# ****结点5到其它点的最短路径****
# 1:  8, 5 -> 4 -> 1
# 2:  5, 5 -> 4 -> 3 -> 2
# 3:  1, 5 -> 4 -> 3
# 4:  6, 5 -> 4
# 5:  0, 5
