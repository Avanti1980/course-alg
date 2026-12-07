def find_hamilton_cycles(
    g: dict[str | int, list[str | int]], s: str
) -> list[list[str | int]]:
    """找出无向图g中从s出发的所有哈密顿回路"""
    n = len(g)  # 点数
    visited = {v: False for v in g}
    visited[s] = True  # 起点标记为已访问
    cycle = [s]
    sol = []

    def backtrack(u: str | int) -> None:
        """递归从u出发找哈密顿回路"""
        for v in g[u]:
            if v == s:
                if len(cycle) == n:  # 构成回路
                    sol.append(cycle + [s])
                continue
            if not visited[v]:
                visited[v] = True
                cycle.append(v)
                backtrack(v)
                cycle.pop()
                visited[v] = False

    backtrack(s)
    return sol


g: dict[str, list[str]] = {
    "a": ["b", "c", "d"],
    "b": ["a", "c"],
    "c": ["a", "b", "d", "e"],
    "d": ["a", "c", "e"],
    "e": ["c", "d"],
}
for c in find_hamilton_cycles(g, "a"):
    print(c)
# ------------------------------
# ['a', 'b', 'c', 'e', 'd', 'a']
# ['a', 'd', 'e', 'c', 'b', 'a']

g: dict[str, list[str]] = {
    "a": ["b", "c", "d"],
    "b": ["a", "c", "f"],
    "c": ["a", "b", "d", "e"],
    "d": ["a", "c", "e"],
    "e": ["c", "d", "f"],
    "f": ["b", "e"],
}
for c in find_hamilton_cycles(g, "c"):
    print(c)
# -----------------------------------
# ['c', 'a', 'b', 'f', 'e', 'd', 'c']
# ['c', 'a', 'd', 'e', 'f', 'b', 'c']
# ['c', 'b', 'f', 'e', 'd', 'a', 'c']
# ['c', 'd', 'a', 'b', 'f', 'e', 'c']
# ['c', 'd', 'e', 'f', 'b', 'a', 'c']
# ['c', 'e', 'f', 'b', 'a', 'd', 'c']

g: dict[int, list[int]] = {  # 全连通图可以输出全排列
    0: [1, 2, 3, 4],
    1: [0, 2, 3, 4],
    2: [0, 1, 3, 4],
    3: [0, 1, 2, 4],
    4: [0, 1, 2, 3],
}
for c in find_hamilton_cycles(g, 0):
    print(c)
# ------------------
# [0, 1, 2, 3, 4, 0]
# [0, 1, 2, 4, 3, 0]
# [0, 1, 3, 2, 4, 0]
# [0, 1, 3, 4, 2, 0]
# [0, 1, 4, 2, 3, 0]
# [0, 1, 4, 3, 2, 0]
# [0, 2, 1, 3, 4, 0]
# [0, 2, 1, 4, 3, 0]
# [0, 2, 3, 1, 4, 0]
# [0, 2, 3, 4, 1, 0]
# [0, 2, 4, 1, 3, 0]
# [0, 2, 4, 3, 1, 0]
# [0, 3, 1, 2, 4, 0]
# [0, 3, 1, 4, 2, 0]
# [0, 3, 2, 1, 4, 0]
# [0, 3, 2, 4, 1, 0]
# [0, 3, 4, 1, 2, 0]
# [0, 3, 4, 2, 1, 0]
# [0, 4, 1, 2, 3, 0]
# [0, 4, 1, 3, 2, 0]
# [0, 4, 2, 1, 3, 0]
# [0, 4, 2, 3, 1, 0]
# [0, 4, 3, 1, 2, 0]
# [0, 4, 3, 2, 1, 0]
