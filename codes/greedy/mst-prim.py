import heapq  # python自带的二叉堆库
from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:  # 结构体类
    w: int  # 权重
    u: str  # 起点
    v: str  # 终点

    def __str__(self) -> str:
        """打印结点时调用"""
        return f"{self.u} - {self.v} ({self.w})"


def prim(g: dict[str, dict[str, int | float]], start: str = "a") -> list[Edge]:
    """最小生成树Prim算法 基于二叉堆实现"""
    mst: list[Edge] = []
    in_mst: set[str] = {start}  # 已在mst中的结点

    # 初始点出发的边都是横跨切割的边
    h: list[tuple[int | float, str, str]] = [
        (weight, start, neighbor) for neighbor, weight in g[start].items()
    ]
    heapq.heapify(h)  # 将列表原地转换成二叉堆

    while h:
        weight, u, v = heapq.heappop(h)  # 弹出堆中权重最小的边(u,v)
        # u已在mst中 若v不在mst中 则(u,v)是横跨切割的轻量边
        if v not in in_mst:
            in_mst.add(v)
            mst.append(Edge(weight, u, v))
            for v_neighbor, weight in g[v].items():  # 遍历v的所有出边
                if v_neighbor not in in_mst:  # v的出边中横跨切割的边
                    heapq.heappush(h, (weight, v, v_neighbor))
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
mst = prim(g)
total_weight = 0
for e in mst:
    total_weight += e.w
    print(e)
print(f"MST权重和为{total_weight}")
# -------------------------------------------
# a - b (4)
# a - h (8)
# h - g (1)
# g - f (2)
# f - c (4)
# c - i (2)
# c - d (7)
# d - e (9)
# MST权重和为37
