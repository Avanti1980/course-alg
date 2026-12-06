from restore_path import restore_path

INF = float("inf")
Numeric = int | float


def topo_sort_dfs(g: dict[str, dict[str, Numeric]], s: str = "s") -> list[str]:
    """基于深度优先搜索(DFS)的拓扑排序"""
    visited: set = set()  # 已访问集合
    order: list[str] = []  # 访问顺序列表

    def dfs(u: str) -> None:
        """递归实现的DFS"""
        if u not in visited:  # 若u未访问过
            visited.add(u)  # 加入已访问集合
            for v in g[u].keys():  # 遍历所有边(u,v)
                dfs(v)
            order.append(u)  # 后序DFS得到结点的逆拓扑序

    dfs(s)
    order.reverse()  # 逆向得到拓扑序
    return order


def dag_sssp(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """基于DFS的有向无环图(DAG)最短路径"""
    order: list[str] = topo_sort_dfs(g, s)  # 拓扑序
    if verbose:
        print(f"拓扑序为 {order}")
    dist: dict[str, Numeric] = {v: INF for v in g}  # 最短路径长度表
    pred: dict[str, str | None] = {v: None for v in g}  # 前驱结点表
    dist[s] = 0
    for k, u in enumerate(order):  # 每个点被遍历时 其所有前驱已就绪
        if verbose:
            print(f"第{k}轮")
        for v, weight in g[u].items():  # 遍历所有边(u,v)
            dv = dist[u] + weight
            if dist[v] > dist[u] + weight:  # 边(u,v)可以松弛
                if verbose:
                    print(f"  松弛边({u},{v}), d[{v}]: {dist[v]} -> {dv}")
                dist[v], pred[v] = dv, u  # 更新距离和前驱
        if verbose:
            print(f"  d表: {dist}")
            print(f"  p表: {pred}")
    return dist, pred


g: dict[str, dict[str, Numeric]] = {
    "s": {"a": 3, "b": 8, "c": 7},
    "a": {"b": 6, "d": 12},
    "b": {"c": -2, "d": 5, "e": 0},
    "c": {"e": 10},
    "d": {"e": 1, "f": -3},
    "e": {"f": 1},
    "f": {},
}
dist, pred = dag_sssp(g)
for t in g:
    path = restore_path(pred, t)
    print(f"{t}: {dist[t]:>2}, {path}")
# -------------------------------------------
# 拓扑序为 ['s', 'a', 'b', 'd', 'c', 'e', 'f']
# 第0轮
#   松弛边(s,a), d[a]: inf -> 3
#   松弛边(s,b), d[b]: inf -> 8
#   松弛边(s,c), d[c]: inf -> 7
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   7, 'd':  inf, 'e':  inf, 'f':  inf}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 's', 'd': None, 'e': None, 'f': None}
# 第1轮
#   松弛边(a,d), d[d]: inf -> 15
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   7, 'd':  15, 'e':  inf, 'f':  inf}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 's', 'd': 'a', 'e': None, 'f': None}
# 第2轮
#   松弛边(b,c), d[c]: 7 -> 6
#   松弛边(b,d), d[d]: 15 -> 13
#   松弛边(b,e), d[e]: inf -> 8
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   6, 'd':  13, 'e':   8, 'f':  inf}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 'b', 'd': 'b', 'e': 'b', 'f': None}
# 第3轮
#   松弛边(d,f), d[f]: inf -> 10
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   6, 'd':  13, 'e':   8, 'f':  10}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 'b', 'd': 'b', 'e': 'b', 'f': 'd'}
# 第4轮
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   6, 'd':  13, 'e':   8, 'f':  10}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 'b', 'd': 'b', 'e': 'b', 'f': 'd'}
# 第5轮
#   松弛边(e,f), d[f]: 10 -> 9
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   6, 'd':  13, 'e':   8, 'f':   9}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 'b', 'd': 'b', 'e': 'b', 'f': 'e'}
# 第6轮
#   d表: {'s':    0, 'a':   3, 'b':   8, 'c':   6, 'd':  13, 'e':   8, 'f':   9}
#   p表: {'s': None, 'a': 's', 'b': 's', 'c': 'b', 'd': 'b', 'e': 'b', 'f': 'e'}
# s:  0, s
# a:  3, s -> a
# b:  8, s -> b
# c:  6, s -> b -> c
# d: 13, s -> b -> d
# e:  8, s -> b -> e
# f:  9, s -> b -> e -> f
