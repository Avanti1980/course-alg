INF = float("inf")
Numeric = int | float


def bellman_ford_dp_2d(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[list[dict[str, Numeric]], dict[str, str]]:
    """动态规划实现bellman-ford算法 采用二维d表"""
    dist: list[dict[str, Numeric]] = [{v: INF for v in g} for _ in range(len(g))]
    pred: dict[str, str | None] = {v: None for v in g}
    dist[0][s] = 0

    for k in range(1, len(g)):
        for u in g:
            dist[k][u] = dist[k - 1][u]
        for u, u_neighbor in g.items():
            for v, w in u_neighbor.items():
                if dist[k][v] > dist[k - 1][u] + w:  # 可以松弛
                    dist[k][v], pred[v] = dist[k - 1][u] + w, u

    if verbose:
        for k, d in enumerate(dist):
            print(f"第{k}轮: {d}")

    return dist, pred


def has_negative_cycle_2d(
    g: list[dict[str, dict[str, Numeric]]], d: dict[str, Numeric]
) -> bool:
    """若还能继续松弛则有负环 对应二维d表"""
    has_negative_cycle: bool = False
    for u, u_neighbor in g.items():
        for v, w in u_neighbor.items():
            if d[-1][u] + w < d[-1][v]:
                has_negative_cycle = True
                break
    return has_negative_cycle


def bellman_ford_dp_1d(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """动态规划实现bellman-ford算法 采用一维d表"""
    dist_prev: dict[str, Numeric] = {v: INF for v in g}
    dist: dict[str, Numeric] = {v: INF for v in g}
    pred: dict[str, str | None] = {v: None for v in g}
    dist_prev[s] = dist[s] = 0

    if verbose:
        print(f"第0轮: {dist}")

    for k in range(1, len(g)):
        for u, u_neighbor in g.items():
            for v, w in u_neighbor.items():
                if dist[v] > dist_prev[u] + w:  # 可以松弛
                    dist[v], pred[v] = dist_prev[u] + w, u
        for u in g:
            dist_prev[u] = dist[u]
        if verbose:
            print(f"第{k}轮: {dist}")
    return dist, pred


def has_negative_cycle_1d(
    g: dict[str, dict[str, Numeric]], d: dict[str, Numeric]
) -> bool:
    """若还能继续松弛则有负环 对应一维d表"""
    has_negative_cycle: bool = False
    for u, u_neighbor in g.items():
        for v, w in u_neighbor.items():
            if d[u] + w < d[v]:
                has_negative_cycle = True
                break
    return has_negative_cycle


def bellman_ford(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """bellman-ford算法 采用一维d表"""
    dist: dict[str, Numeric] = {v: INF for v in g}
    pred: dict[str, str | None] = {v: None for v in g}
    dist[s] = 0

    if verbose:
        print(f"第0轮: {dist}")

    for k in range(1, len(g)):
        updated: bool = False
        for u, u_neighbor in g.items():
            for v, w in u_neighbor.items():
                if dist[v] > dist[u] + w:  # 可以松弛
                    dist[v], pred[v] = dist[u] + w, u
                    updated = True
        if not updated:
            break
        if verbose:
            print(f"第{k}轮: {dist}")
    return dist, pred
