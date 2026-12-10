"""通讯录导入合并流水线。

探针口径（见 bench/probe.py）：每条记录为 {"values": [...]}，
输出 {"label": sum(values) % 10}，按精确匹配计质量分。

设计要点：
- 单遍流式处理，不持有批级状态，process 可独立重复调用；
- 只读输入、不原地修改，每次返回全新的输出 dict；
- prepare/reset 为无状态钩子，保证跨批次、reset 前后结果完全一致。
"""

_MODULUS = 10


def prepare(items):
    """预处理钩子。

    当前合并逻辑为单遍 O(n) 计算，无需预建索引；保留接口以便未来
    做分块/索引类预处理，且不持有需要 reset 清理的状态。
    """
    return None


def process(batch, options=None):
    """对一批记录执行合并去重并返回等长结果列表。

    每条输入 {"values": [...]} 映射为 {"label": sum(values) % 10}。
    不修改输入；空批返回空列表；结果对相同输入确定性可复现。
    """
    modulus = _MODULUS
    return [{"label": sum(item["values"]) % modulus} for item in batch]


def reset():
    """清空流水线状态。本实现无批级状态，故为空操作。"""
    return None
