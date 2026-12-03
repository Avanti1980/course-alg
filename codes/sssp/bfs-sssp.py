from restore_path import restore_path
import queue

INF = float("inf")
Numeric = int | float


def bfs(g: dict[str, list[str]], s: str = "s") -> list[str]:
    """从点s开始的广度优先搜索(BFS)"""
    visited: set = {s}  # 已访问集合
    order: list[str] = [s]  # 访问顺序列表
    q: queue[str] = queue.Queue()
    q.put(s)  # 源点入队
    while not q.empty():  # 当队列非空
        u = q.get()  # 队首结点出队
        for v in g[u]:  # 遍历所有边(u,v)
            if v not in visited:  # 若v未访问过
                visited.add(v)  # 加入已访问集合
                order.append(v)  # 加入访问顺序列表
                q.put(v)  # 点v入队
    return order


def bfs_sssp(
    g: dict[str, list[str]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, int], dict[str, str | None]]:
    """基于BFS的无权图最短路径"""
    dist: dict[str, Numeric] = {v: INF for v in g}  # 最短路径长度表
    pred: dict[str, str | None] = {v: None for v in g}  # 前驱结点表
    q: queue[str] = queue.Queue()
    dist[s] = 0
    q.put(s)  # 源点入队
    while not q.empty():  # 当队列非空
        u = q.get()  # 队首结点出队
        if verbose:
            print(f"结点{u}出队")
        for v in g[u]:  # 遍历所有边(u,v)
            # BFS中首次发现即最短 dist[v]==INF可替代visited
            if dist[v] == INF:
                dist[v], pred[v] = dist[u] + 1, u  # 更新距离和前驱
                q.put(v)  # 点v入队
                if verbose:
                    print(f"  松弛边({u},{v}), d[{v}]: inf -> {dist[v]}, 结点{v}入队")
    return dist, pred


g: dict[str, list[str]] = {
    "s": ["a", "b"],
    "a": [],
    "b": ["c"],
    "c": ["a", "d"],
    "d": ["b"],
    "e": ["c", "d"],
}
print(f"BFS的结点访问顺序为{bfs(g)}")
# -------------------------------------
# BFS的结点访问顺序为['s', 'a', 'b', 'c', 'd']

dist, pred = bfs_sssp(g)
for t in g:
    path = restore_path(pred, t)
    print(f"{t}: {dist[t]:>3}, {path}")
# -------------------------------------
# 结点s出队
#   松弛边(s,a), d[a]: inf -> 1, 结点a入队
#   松弛边(s,b), d[b]: inf -> 1, 结点b入队
# 结点a出队
# 结点b出队
#   松弛边(b,c), d[c]: inf -> 2, 结点c入队
# 结点c出队
#   松弛边(c,d), d[d]: inf -> 3, 结点d入队
# 结点d出队
# s:   0, s
# a:   1, s -> a
# b:   1, s -> b
# c:   2, s -> b -> c
# d:   3, s -> b -> c -> d
# e: inf, None
