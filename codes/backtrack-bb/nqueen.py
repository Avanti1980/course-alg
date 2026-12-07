def is_safe(queen: list[int], row: int, col: int) -> bool:
    """判断(row,col)是否不被已放置的皇后攻击"""
    for i in range(row):
        if queen[i] == col or abs(row - i) == abs(queen[i] - col):
            return False
    return True


def solve_nqueen_rec(n: int) -> int:
    """递归版回溯"""
    queen: list[int] = [0] * n  # 解是n元组
    count: int = 0  # 解计数

    def backtrack(row: int) -> None:
        """递归放置第row行的皇后"""
        nonlocal count
        for col in range(n):  # 遍历每行的n格
            if is_safe(queen, row, col):  # 当前位置不会被攻击
                queen[row] = col
                if row == n - 1:  # 已到最后1行
                    count += 1  # 解计数+1
                    print(queen)
                else:
                    backtrack(row + 1)

    backtrack(0)
    return count


def solve_nqueen_iter(n: int) -> int:
    """循环版回溯"""
    queen: list[int] = [0] * n  # 解是n元组
    count: int = 0  # 解计数
    row: int = 0
    queen[0] = 0  # 先将第1行的皇后放在第1列
    while row >= 0:  # 全部格都检测完后会回溯到第-1行
        if queen[row] < n:  # 当前行未检测到最后1列
            if is_safe(queen, row, queen[row]):  # 当前位置不会被攻击
                if row == n - 1:  # 已到最后1行
                    count += 1  # 解计数+1
                    print(queen)
                    row -= 1  # 回溯到上1行
                    if row >= 0:
                        queen[row] += 1  # 上1行的皇后右移1格
                else:
                    row += 1  # 继续放置下1行的皇后
                    queen[row] = 0  # 将下1行的皇后放在第1列
            else:  # 当前位置会被攻击
                queen[row] += 1  # 右移1格
        else:  # 当前行已检测到最后1列
            row -= 1  # 回溯到上1行
            if row >= 0:
                queen[row] += 1  # 上1行的皇后右移1格
    return count


n = 4
print("递归版解数:", solve_nqueen_rec(n))
print("循环版解数:", solve_nqueen_iter(n))
# --------------------------------
# [1, 3, 0, 2]
# [2, 0, 3, 1]
# 递归版解数: 2
# [1, 3, 0, 2]
# [2, 0, 3, 1]
# 循环版解数: 2
