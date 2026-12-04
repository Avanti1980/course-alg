import numpy as np

INF = float("inf")
Numeric = int | float


def init_p(w: np.ndarray[float]) -> np.ndarray[np.int64]:  # 初始化前驱矩阵
    n = w.shape[0]
    p = np.full((n, n), -1, dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if j != i and not np.isinf(w[i, j]):
                p[i, j] = i + 1
    return p


def sp_all_dp(w: np.ndarray[float]) -> tuple[np.ndarray[float], np.ndarray[np.int64]]:
    n = w.shape[0]
    l = w.copy()
    p = init_p(w)  # 初始化前驱矩阵
    for _ in range(n - 2):
        ll = l.copy()
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    cand = ll[i, k] + w[k, j]
                    if cand < l[i, j]:
                        l[i, j], p[i, j] = cand, k + 1  # 更新
    return l, p


def sp_all_dp_plus(
    w: np.ndarray[float],
) -> tuple[np.ndarray[float], np.ndarray[np.int64]]:
    n = w.shape[0]
    l = w.copy()
    p = init_p(w)  # 初始化前驱矩阵
    m = 1
    while m < n - 1:
        ll = l.copy()
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    cand = ll[i, k] + ll[k, j]
                    if cand < l[i, j]:
                        l[i, j], p[i, j] = cand, p[k, j]  # 更新
        m *= 2
    return l, p


def floyd_warshall(
    w: np.ndarray[float],
) -> tuple[np.ndarray[float], np.ndarray[np.int64]]:
    n = w.shape[0]
    d = w.copy()
    p = init_p(w)  # 初始化前驱矩阵
    for k in range(n):
        dd = d.copy()
        for i in range(n):
            for j in range(n):
                cand = dd[i, k] + dd[k, j]
                if cand < d[i, j]:
                    d[i, j], p[i, j] = cand, p[k, j]  # 更新
    return d, p


# 邻接矩阵
w: np.ndarray[float] = np.array(
    [
        [0, 3, 8, INF, -4],
        [INF, 0, INF, 1, 7],
        [INF, 4, 0, INF, INF],
        [2, INF, -5, 0, INF],
        [INF, INF, INF, 6, 0],
    ],
    dtype=float,
)
# print(sp_all_dp(w))
# print(sp_all_dp_plus(w))
print(floyd_warshall(w))
