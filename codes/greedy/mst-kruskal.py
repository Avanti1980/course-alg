from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:  # 结构体类
    w: int  # 权重
    u: str  # 起点
    v: str  # 终点

    def __str__(self) -> str:
        """打印结点时调用"""
        return f"{self.u} - {self.v} ({self.w})"


class UnionFind:  # 并查集类
    def __init__(self, nodes: list[str]) -> None:
        """类初始化函数"""
        self.parent: dict[str, str] = {n: n for n in nodes}
        self.size: dict[str, int] = {n: 1 for n in nodes}

    def find(self, node: str) -> str:
        """返回node所在树的根结点 递归实现"""
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, a: str, b: str) -> bool:
        """合并a、b所在集合 成功合并返回True 已在同一集合返回False"""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # 按大小合并 小的挂到大的下面
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def kruskal(g: dict[str, dict[str, int | float]]) -> list[Edge]:
    """最小生成树Kruskal算法 基于并查集实现"""

    # 将所有边按三元组(权重,起点,终点)保存进列表
    edges: list[tuple[int, str, str]] = []
    seen: set[tuple[str, str]] = set()
    for u in g:
        for v in g[u]:
            if (v, u) not in seen:  # 去重 (u,v)和(v,u)只保存一个
                seen.add((u, v))
                edges.append((g[u][v], u, v))
    edges.sort()  # 按权重排序

    uf = UnionFind(g.keys())  # 并查集初始化
    mst: list[Edge] = []

    # 遍历所有边 若为横跨切割的轻量边 合并两个端点所在的树
    for w, u, v in edges:
        if uf.union(u, v):
            mst.append(Edge(w, u, v))
            if len(mst) == len(g) - 1:  # 已有|V|-1条边则提前退出
                break

    return mst


g = {  # 无向图邻接表 {node: {neighbor: weight}}
    "a": {"b": 4, "h": 8},
    "b": {"a": 4, "c": 8, "h": 11},
    "c": {"b": 8, "d": 7, "i": 2, "f": 4},
    "d": {"c": 7, "e": 9, "f": 14},
    "e": {"d": 9, "f": 10},
    "f": {"c": 4, "d": 14, "e": 10, "g": 2},
    "g": {"f": 2, "h": 1, "i": 6},
    "h": {"a": 8, "b": 11, "g": 1, "i": 7},
    "i": {"c": 2, "g": 6, "h": 7},
}

mst = kruskal(g)
total_weight = 0
for e in mst:
    total_weight += e.w
    print(e)
print(f"MST权重和为{total_weight}")
# -------------------------------------------
# g - h (1)
# c - i (2)
# f - g (2)
# a - b (4)
# c - f (4)
# c - d (7)
# a - h (8)
# d - e (9)
# MST权重和为37
