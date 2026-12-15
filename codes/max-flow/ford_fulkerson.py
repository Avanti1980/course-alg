import itertools
import queue
import heapq

INF = float("inf")
Numeric = int | float


def _initialize_flow(c: dict[str, dict[str, Numeric]]) -> dict[str, dict[str, Numeric]]:
    """初始化流"""
    return {u: {v: 0 for v in c[u]} for u in c}


def _res_net(
    c: dict[str, dict[str, Numeric]], f: dict[str, dict[str, Numeric]]
) -> dict[str, dict[str, Numeric]]:
    """计算残存网络"""
    c_f = {u: {} for u in c}
    for u in c:
        for v, cap in c[u].items():
            flow = f[u][v]
            if flow < cap:  # 正向不是满流量
                c_f[u][v] = cap - flow
            if flow > 0:  # 正向不是无流量
                c_f[v][u] = flow
    return c_f


# ---------- 增广路径策略 ----------


def _dfs_rec(
    c_f: dict[str, dict[str, Numeric]],
    pred: dict[str, str],
    visited: set,
    u: str,
    t: str = "t",
) -> None:
    """深度优先 递归"""
    if u == t:
        return
    for v in c_f[u]:  # 残存网络中有边(u,v)
        if v not in visited:
            visited.add(v)
            pred[v] = u
            _dfs_rec(c_f, pred, visited, v, t)


def _dfs_stack(
    c_f: dict[str, dict[str, Numeric]], s: str = "s", t: str = "t"
) -> dict[str, str]:
    """深度优先 栈"""
    pred: dict[str, str] = {}
    visited: set = {s}
    stack: list = [s]
    while stack:
        u = stack.pop()
        for v in c_f[u]:
            if v not in visited:
                visited.add(v)
                pred[v] = u
                if v == t:
                    return pred
                stack.append(v)
    return pred


def _bfs(
    c_f: dict[str, dict[str, Numeric]], s: str = "s", t: str = "t"
) -> dict[str, str]:
    """广度优先"""
    pred: dict[str, str] = {}
    visited: set = {s}
    q: queue[str] = queue.Queue()
    q.put(s)  # 源点入队
    while not q.empty():  # 当队列非空
        u = q.get()  # 队首点u出队
        for v in c_f[u]:
            if v not in visited:
                visited.add(v)
                pred[v] = u
                if v == t:
                    return pred
                q.put(v)  # 点v入队
    return pred


def _longest_path(
    c_f: dict[str, dict[str, Numeric]], s: str = "s", t: str = "t"
) -> dict[str, str]:
    """穷举最长简单路径 (NP难)"""
    nodes: list[str] = [u for u in c_f if u != s and u != t]
    for k in range(len(nodes), 0, -1):
        for comb in itertools.combinations(nodes, k):  # 按结点数从多到少遍历幂集
            for perm in itertools.permutations(comb):  # 对某个结点子集 遍历全排列
                # s -> perm[0] -> ... -> perm[-1] -> t
                if perm[0] not in c_f[s] or t not in c_f[perm[-1]]:
                    continue
                if all(perm[j] in c_f[perm[j - 1]] for j in range(1, k)):
                    pred: dict[str, str] = {t: perm[-1]}
                    for j in range(k - 1, 0, -1):
                        pred[perm[j]] = perm[j - 1]
                    pred[perm[0]] = s
                    return pred
    return {}


def _max_res_cap(c_f: dict[str, dict[str, Numeric]], s: str = "s") -> dict[str, str]:
    """将路径长度定义为负残存容量 最大残存容量就是最小路径长度 化用Dijkstra"""
    dist: dict[str, Numeric] = {s: -INF}
    pred: dict[str, str] = {}
    h: list[tuple[Numeric, str]] = [(-INF, s)]
    S: set = set()
    while h:
        neg_res_cap_u, u = heapq.heappop(h)
        if u in S:
            continue
        S.add(u)
        for v, cap in c_f[u].items():
            if v in S:
                continue
            neg_bottleneck_v = max(neg_res_cap_u, -cap)
            if neg_bottleneck_v < dist.get(v, 0):
                dist[v] = neg_bottleneck_v
                pred[v] = u
                heapq.heappush(h, (neg_bottleneck_v, v))
    return pred


def _increase_flow(
    c_f: dict[str, dict[str, Numeric]],
    f: dict[str, dict[str, Numeric]],
    pred: dict[str, str],
    s: str = "s",
    t: str = "t",
) -> tuple[list[tuple[str, str]], Numeric]:
    """增大流"""

    # 将增广路径由前驱结点表pred转成边列表path
    path: list[tuple[str, str]] = []
    v: str = t
    while v != s:
        u = pred[v]
        path.append((u, v))
        v = u
    path.reverse()

    res_cap: Numeric = min(c_f[u][v] for u, v in path)  # 确定残存容量

    for u, v in path:
        if v in f[u]:
            f[u][v] += res_cap  # 正向边流量增大
        else:
            f[v][u] -= res_cap  # 反向边流量减小

    return path, res_cap


def ford_fulkerson(
    c: dict[str, dict[str, Numeric]],
    mode: int = 5,
    s: str = "s",
    t: str = "t",
    verbose: bool = True,
) -> None:
    """算法主流程"""
    i: int = 1
    f = _initialize_flow(c)  # 初始化流值为零

    while True:
        c_f = _res_net(c, f)  # 计算残存网络
        if verbose:
            print(f"第{i}轮\n  当前的流: {f}\n  残存网络: {c_f}")

        match mode:
            case 1:  # 深度优先 递归
                pred = {}
                _dfs_rec(c_f, pred, {s}, s, t)
            case 2:  # 深度优先 栈
                pred = _dfs_stack(c_f, s, t)
            case 3:  # 广度优先 队列
                pred = _bfs(c_f, s, t)
            case 4:  # 最多边数
                pred = _longest_path(c_f, s, t)
            case 5:  # 最大残存容量
                pred = _max_res_cap(c_f, s)  # t不一定会用
            case _:
                raise ValueError(f"mode取值必须是{1,2,3,4,5}!")

        if t not in pred:  # 若汇点不可达 已找到最大流
            print(f"最大流值: {sum(f[s].values())}")
            return

        path, res_cap = _increase_flow(c_f, f, pred, s, t)  # 增大当前流
        if verbose:
            print(f"  增广路径: {path}\n  残存容量: {res_cap}")
        i += 1
