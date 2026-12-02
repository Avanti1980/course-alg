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
    order.reverse()  # 逆转得到拓扑序
    return order


def dag_sssp(
    g: dict[str, dict[str, Numeric]], s: str = "s"
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """基于DFS的有向无环图(DAG)最短路径"""
    order: list[str] = topo_sort_dfs(g, s)  # 拓扑序
    dist: dict[str, float | int] = {v: INF for v in g}  # 最短路径长度表
    pred: dict[str, str | None] = {v: None for v in g}  # 前驱结点表
    dist[s] = 0
    for u in order:  # 每个点被松弛时 其所有前驱已就绪
        for v, weight in g[u].items():  # 遍历所有边(u,v)
            if dist[v] > dist[u] + weight:  # 边(u,v)可以松弛
                dist[v], pred[v] = dist[u] + weight, u  # 更新距离和前驱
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
# s:  0, s
# a:  3, s -> a
# b:  8, s -> b
# c:  6, s -> b -> c
# d: 13, s -> b -> d
# e:  8, s -> b -> e
# f:  9, s -> b -> e -> f
