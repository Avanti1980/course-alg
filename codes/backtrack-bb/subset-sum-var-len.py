def subset_sum(w: list[int], M: int, verbose: bool = True) -> list[tuple[int]]:
    """子集和数 变长元组"""
    n: int = len(w)  # 数的个数
    x: list[int] = []  # 当前选中的数的索引
    sol: list[tuple[int]] = []

    suffix = [0] * (n + 1)  # 后缀和 suffix[i] = w[i] + ... + w[n-1]
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + w[i]

    def backtrack(i: int, s: int, left: int) -> None:
        """待选数最小索引 已选数之和 剩余数之和"""
        if verbose:
            print(f"({i + 1}, {s}, {left})")
        if s == M:  # 找到一个解
            sol.append(tuple(str(w[j]) for j in x))
            return
        if i == n or s + left < M:  # 剪枝
            return
        for j in range(i, n):  # 依次尝试选择 w_i, w_i+1, ..., w_n
            if s + w[j] > M:  # 剪枝
                break
            x.append(j)
            backtrack(j + 1, s + w[j], suffix[j + 1])
            x.pop()

    backtrack(0, 0, sum(w))
    return sol


w, M = [5, 10, 12, 13, 15, 18], 30
for c in subset_sum(w, M):
    print(" + ".join(c) + f" = {M}")
# ---------------------------
# (1, 0, 73)
# (2, 5, 68)
# (3, 15, 58)
# (4, 27, 46)
# (5, 28, 33)
# (6, 30, 18)
# (4, 17, 46)
# (5, 30, 33)
# (5, 18, 33)
# (6, 20, 18)
# (7, 23, 0)
# (3, 10, 58)
# (4, 22, 46)
# (5, 23, 33)
# (6, 25, 18)
# (7, 28, 0)
# (4, 12, 46)
# (5, 25, 33)
# (6, 27, 18)
# (7, 30, 0)
# (5, 13, 33)
# (6, 28, 18)
# (6, 15, 18)
# (7, 18, 0)
# 5 + 10 + 15 = 30
# 5 + 12 + 13 = 30
# 12 + 18 = 30
