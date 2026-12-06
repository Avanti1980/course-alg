import heapq

INF = float("inf")
Numeric = int | float


def dijkstra_no_negative(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """基于二叉堆实现的dijkstra算法 不能有负边"""
    dist: dict[str, Numeric] = {v: INF for v in g}
    pred: dict[str, str | None] = {v: None for v in g}
    dist[s] = 0

    h: list[tuple[Numeric, str]] = [(0, s)]
    S: set = set()
    step: int = 0

    while h:
        step += 1
        du, u = heapq.heappop(h)  # 最小元出堆
        if du != dist[u]:
            if verbose:  # python的heapq不支持decrease-key操作 需结合懒惰删除
                print(f"第{step}轮: 边({u},{du})出堆, 过期值, 丢弃")
            continue
        if verbose:
            print(f"第{step}轮: 边({u},{du})出堆")

        dist[u] = du  # 此时du已是最短路径长度
        S.add(u)  # 点u加入集合S

        for v, w in g[u].items():  # 遍历u的所有出边(u,v)
            dv = du + w
            if v not in S and dist[v] > dv:  # 可以松弛
                if verbose:
                    print(
                        f"  松弛边({u},{v}), d[{v}]: {dist[v]} -> {dv}, 边({v},{dv})入堆"
                    )
                dist[v], pred[v] = dv, u
                heapq.heappush(h, (dv, v))  # 入堆
    return dist, pred


def dijkstra(
    g: dict[str, dict[str, Numeric]], s: str = "s", verbose: bool = True
) -> tuple[dict[str, Numeric], dict[str, str]]:
    """基于二叉堆实现的dijkstra算法 可以有负边"""
    dist: dict[str, Numeric] = {v: INF for v in g}
    pred: dict[str, str | None] = {v: None for v in g}
    dist[s] = 0

    h: list[tuple[Numeric, str]] = [(0, s)]
    step: int = 0

    while h:
        step += 1
        du, u = heapq.heappop(h)  # 最小元出堆
        if du != dist[u]:
            if verbose:  # python的heapq不支持decrease-key操作 需结合懒惰删除
                print(f"第{step}轮: 边({u},{du})出堆, 过期值, 丢弃")
            continue
        if verbose:
            print(f"第{step}轮: ({u},{du})出堆")

        for v, w in g[u].items():  # 遍历u的所有出边(u,v)
            dv = du + w
            if dv < dist[v]:  # 可以松弛
                if verbose:
                    print(f"  松弛边({u},{v}): {dist[v]} -> {dv}, 边({v},{dv})入堆")
                dist[v], pred[v] = dv, u
                heapq.heappush(h, (dv, v))  # 入堆
    return dist, pred
