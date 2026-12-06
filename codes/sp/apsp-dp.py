import copy

INF = float("inf")
Numeric = int | float


def init_p(w: list[list[Numeric]]) -> list[list[int | None]]:
    """初始化前驱矩阵"""
    n = len(w)
    p = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if j != i and w[i][j] != INF:
                p[i][j] = i + 1
    return p


def sp_all_dp(
    w: list[list[Numeric]], verbose: bool = True
) -> tuple[list[list[Numeric]], list[list[int | None]]]:
    """最朴素的动态规划 四重循环"""
    n = len(w)
    p = init_p(w)  # 初始化前驱矩阵
    l = copy.deepcopy(w)
    for t in range(n - 1):
        ll = copy.deepcopy(l)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    cand = ll[i][k] + w[k][j]
                    if cand < l[i][j]:  # 可以松弛
                        l[i][j], p[i][j] = cand, k + 1  # 更新
        if verbose:
            print(f"第{t+1}轮")
            print(f"l = {l}")
            print(f"p = {p}")
    return l, p


def sp_all_dp_plus(
    w: list[list[Numeric]], verbose: bool = True
) -> tuple[list[list[Numeric]], list[list[int | None]]]:
    """最外层循环加速"""
    n = len(w)
    p = init_p(w)  # 初始化前驱矩阵
    l = copy.deepcopy(w)
    t = 0
    m = 1
    while m < n - 1:
        ll = copy.deepcopy(l)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    cand = ll[i][k] + ll[k][j]
                    if cand < l[i][j]:  # 可以松弛
                        l[i][j], p[i][j] = cand, p[k][j] + 1  # 更新
        m *= 2
        t += 1
        if verbose:
            print(f"第{t}轮")
            print(f"l = {l}")
            print(f"p = {p}")
    return l, p


def floyd_warshall(
    w: list[list[Numeric]], verbose: bool = True
) -> tuple[list[list[Numeric]], list[list[int | None]]]:
    """聪明的动态规划 三重循环"""
    n = len(w)
    p = init_p(w)  # 初始化前驱矩阵
    d = w
    for k in range(n):
        dd = copy.deepcopy(d)
        for i in range(n):
            for j in range(n):
                cand = dd[i][k] + dd[k][j]
                if cand < d[i][j]:  # 可以松弛
                    d[i][j], p[i][j] = cand, p[k][j]  # 更新
        if verbose:
            print(f"第{k+1}轮")
            print(f"d = {d}")
            print(f"p = {p}")
    return d, p


w: list[list[Numeric]] = [
    [0, 3, 8, INF, -4],
    [INF, 0, INF, 1, 7],
    [INF, 4, 0, INF, INF],
    [2, INF, -5, 0, INF],
    [INF, INF, INF, 6, 0],
]
l, p = sp_all_dp(w, verbose=False)
l, p = sp_all_dp_plus(w, verbose=False)
l, p = floyd_warshall(w)
