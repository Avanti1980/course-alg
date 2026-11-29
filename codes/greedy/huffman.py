import heapq  # python自带的二叉堆库


class HuffmanNode:  # 编码树结点类
    def __init__(self, symbol: str, frequency: int | float) -> None:
        """类初始化函数"""
        self.symbol = symbol
        self.frequency = frequency
        self.left = None
        self.right = None

    def __lt__(self, other: HuffmanNode) -> bool:
        """比较两个HuffmanNode实例时调用"""
        return self.frequency < other.frequency


def _merge(left_node: HuffmanNode, right_node: HuffmanNode) -> HuffmanNode:
    """合并两个结点"""
    merged_node = HuffmanNode(None, left_node.frequency + right_node.frequency)
    merged_node.left, merged_node.right = left_node, right_node
    return merged_node


def _get_min_freq(l: list[HuffmanNode]) -> HuffmanNode:
    """删除并返回结点列表中频率最小的结点"""
    node, index = l[0], 0
    for i in range(1, len(l)):
        if l[i] < node:
            node, index = l[i], i
    return l.pop(index)


def build_huffman_tree_elementary(C: dict[str, int]) -> HuffmanNode:
    """构建霍夫曼树 用列表保存结点"""
    l = [HuffmanNode(symbol, frequency) for symbol, frequency in C.items()]
    while len(l) > 1:  # 最终只剩编码树的根结点
        left_node = _get_min_freq(l)  # 频率最小的结点
        right_node = _get_min_freq(l)  # 频率次小的结点
        l.append(_merge(left_node, right_node))  # 插入合并的结点
    return l[0]


def build_huffman_tree_advanced(C: dict[str, int]) -> HuffmanNode:
    """构建霍夫曼树 用二叉堆保存结点"""
    l = [HuffmanNode(symbol, frequency) for symbol, frequency in C.items()]
    heapq.heapify(l)  # 将列表原地转换成二叉堆 线性复杂度
    while len(l) > 1:  # 最终只剩编码树的根结点
        left_node = heapq.heappop(l)  # 频率最小的结点
        right_node = heapq.heappop(l)  # 频率次小的结点
        heapq.heappush(l, _merge(left_node, right_node))  # 插入合并的结点
    return l[0]


def huffman_codes(
    node: HuffmanNode, current_code: str = "", code_map: dict = None
) -> dict[str, int | float]:
    """输入霍夫曼树根节点 获取字符编码 递归实现"""
    if code_map is None:
        code_map = {}
    if node is not None:
        if node.symbol is not None:  # 字符对应的结点
            code_map[node.symbol] = current_code
        huffman_codes(node.left, current_code + "0", code_map)
        huffman_codes(node.right, current_code + "1", code_map)
    return code_map


C = {"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5}
for f in [build_huffman_tree_elementary, build_huffman_tree_advanced]:
    huffman_tree_root = f(C)
    huffman_code_map = huffman_codes(huffman_tree_root)
    print(huffman_code_map)
# ----------------------------------------------------
# {'a': '0', 'c': '100', 'b': '101', 'f': '1100', 'e': '1101', 'd': '111'}
# {'a': '0', 'c': '100', 'b': '101', 'f': '1100', 'e': '1101', 'd': '111'}
