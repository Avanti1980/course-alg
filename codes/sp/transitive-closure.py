import copy


def init_p(w: list[list[bool]]) -> list[list[int | None]]:
    """初始化前驱矩阵"""
    n = len(w)
    p = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if j != i and w[i][j]:
                p[i][j] = i + 1
    return p


def transitive_closure(
    w: list[list[bool]], verbose: bool = True
) -> tuple[list[list[bool]], list[list[int | None]]]:
    """化用Floyd-Warshall算法求传递闭包"""
    n = len(w)
    p = init_p(w)  # 初始化前驱矩阵
    t = copy.deepcopy(w)
    for k in range(n):
        tt = copy.deepcopy(t)
        for i in range(n):
            for j in range(n):
                cand = tt[i][k] & tt[k][j]
                if not tt[i][j] and cand:
                    t[i][j], p[i][j] = cand, p[k][j]  # 更新

        if verbose:
            print(f"第{k+1}轮")
            print(f"t = {t}")
            print(f"p = {p}")
    return t, p


w: list[list[bool]] = [
    [True, False, False, False],
    [False, True, True, True],
    [False, True, True, False],
    [True, False, True, True],
]
t, p = transitive_closure(w)
