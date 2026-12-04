import numpy as np

INF = float("inf")


def transitive_closure(w: np.ndarray[float]) -> np.ndarray[bool]:
    n = w.shape[0]
    t = np.zeros((n, n), dtype=np.bool)
    for i in range(n):
        for j in range(n):
            if i == j or w[i, j] == 1:
                t[i, j] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                t[i, j] = t[i, j] | (t[i, k] & t[k, j])  # 更新t
    return t


# 邻接矩阵
w: np.ndarray[float] = np.array(
    [
        [0, INF, INF, INF],
        [INF, 0, 1, 1],
        [INF, 1, 0, INF],
        [1, INF, 1, 0],
    ],
    dtype=float,
)
print(transitive_closure(w))
