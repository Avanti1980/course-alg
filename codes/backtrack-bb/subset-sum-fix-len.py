def subset_sum(w: list[int], M: int, verbose: bool = True) -> list[tuple[int]]:
    """子集和数 定长元组"""
    n: int = len(w)  # 数的个数
    x: list[int] = [0] * n  # 解是n元组
    sol: list[tuple[int]] = []

    def backtrack(i: int, s: int, left: int) -> None:
        """待选数索引 已选数之和 剩余数之和"""
        if verbose:
            print(f"({i + 1}, {s}, {left})")
        if s == M:  # 找到一个解
            sol.append(tuple(x))
            return
        if i == n or s + left < M or s + w[i] > M:  # 剪枝
            return
        if s + w[i] <= M:  # 选w[i]
            x[i] = 1
            backtrack(i + 1, s + w[i], left - w[i])
            x[i] = 0
        if s + left - w[i] >= M:  # 不选w[i]
            x[i] = 0
            backtrack(i + 1, s, left - w[i])

    backtrack(0, 0, sum(w))
    return sol


w, M = [5, 10, 12, 13, 15, 18], 30
for c in subset_sum(w, M):
    print(c)
# ---------------------------
# (1, 0, 73)
# (2, 5, 68)
# (3, 15, 58)
# (4, 27, 46)
# (4, 15, 46)
# (5, 28, 33)
# (5, 15, 33)
# (6, 30, 18)
# (6, 15, 18)
# (3, 5, 58)
# (4, 17, 46)
# (5, 30, 33)
# (5, 17, 33)
# (4, 5, 46)
# (5, 18, 33)
# (5, 5, 33)
# (6, 20, 18)
# (2, 0, 68)
# (3, 10, 58)
# (4, 22, 46)
# (4, 10, 46)
# (5, 23, 33)
# (5, 10, 33)
# (6, 25, 18)
# (3, 0, 58)
# (4, 12, 46)
# (5, 25, 33)
# (5, 12, 33)
# (6, 27, 18)
# (6, 12, 18)
# (7, 30, 0)
# (4, 0, 46)
# (5, 13, 33)
# (6, 28, 18)
# (6, 13, 18)
# (5, 0, 33)
# (6, 15, 18)
# (1, 1, 0, 0, 1, 0)
# (1, 0, 1, 1, 0, 0)
# (0, 0, 1, 0, 0, 1)
