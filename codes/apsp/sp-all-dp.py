import numpy as np

INF = float("inf")


def init_p(w: np.ndarray) -> np.ndarray:  # 初始化前驱矩阵
    n = w.shape[0]
    p = np.full((n, n), None)
    for i in range(n):
        for j in range(n):
            if j != i and not np.isinf(w[i, j]):
                p[i, j] = i + 1
    return p


def sp_all_dp(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    n = w.shape[0]
    l = np.array(w, copy=True)
    p = init_p(w)  # 初始化前驱矩阵
    for _ in range(n - 2):
        ll = np.array(l, copy=True)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if ll[i, k] + w[k, j] < l[i, j]:
                        l[i, j] = ll[i, k] + w[k, j]  # 更新L
                        p[i, j] = k + 1  # 更新前驱
    return l, p


def sp_all_dp_plus(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    n = w.shape[0]
    l = np.array(w, copy=True)
    p = init_p(w)  # 初始化前驱矩阵
    m = 1
    while m < n - 1:
        ll = np.array(l, copy=True)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if ll[i, k] + ll[k, j] < l[i, j]:
                        l[i, j] = ll[i, k] + ll[k, j]  # 更新L
                        p[i, j] = p[k, j]  # 更新前驱
        m *= 2
    return l, p


def floyd_warshall(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    n = w.shape[0]
    d = np.array(w, copy=True)
    p = init_p(w)  # 初始化前驱矩阵
    for k in range(n):
        dd = np.array(d, copy=True)
        for i in range(n):
            for j in range(n):
                if dd[i, k] + dd[k, j] < d[i, j]:
                    d[i, j] = dd[i, k] + dd[k, j]  # 更新d
                    p[i, j] = p[k, j]  # 更新前驱
        print(d)
        print(p)
    return d, p


# 邻接矩阵
w = np.array(
    [
        [0, 3, 8, INF, -4],
        [INF, 0, INF, 1, 7],
        [INF, 4, 0, INF, INF],
        [2, INF, -5, 0, INF],
        [INF, INF, INF, 6, 0],
    ]
)
print(sp_all_dp(w))
print(sp_all_dp_plus(w))
print(floyd_warshall(w))
