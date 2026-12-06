def restore_path(pred: dict[str, str | None], t: str, s: str = "s") -> str | None:
    """根据前驱结点表恢复s到t的最短路径"""
    if pred[t] is None and t != s:  # 不存在s->t的路径
        return None
    path: list[str] = []
    curr: str = t
    while curr is not None:
        path.append(curr)
        curr = pred[curr]
    path.reverse()
    return " -> ".join(path)
