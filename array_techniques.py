# ==========================
# 数组与双指针/窗口/单调结构模板
# 包含：二分答案、三分、双指针、滑动窗口、单调栈、单调队列
# ==========================

from collections import deque
from typing import Callable, List

# --------------------------
# 1. 二分答案（最小化可行值）
# --------------------------
def binary_search_answer(low: int, high: int, check: Callable[[int], bool]) -> int:
    """
    在闭区间 [low, high] 上二分，返回最小的满足 check(x) 的 x。
    要求：check(x) 为关于 x 的单调（True/False）函子。
    """
    ans = high
    while low <= high:
        mid = (low + high) // 2
        if check(mid):
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans

# --------------------------
# 2. 三分（单峰/单谷函数最值，整数/浮点）
# --------------------------
def ternary_search_integer(low: int, high: int, f: Callable[[int], int], maximize: bool = True) -> int:
    """在整数区间 [low, high] 上对单峰/单谷函数做三分，返回最优点（近似）。"""
    while high - low > 3:
        m1 = low + (high - low) // 3
        m2 = high - (high - low) // 3
        if maximize:
            if f(m1) < f(m2):
                low = m1 + 1
            else:
                high = m2 - 1
        else:
            if f(m1) > f(m2):
                low = m1 + 1
            else:
                high = m2 - 1
    best_x = low
    best_val = f(best_x)
    for x in range(low + 1, high + 1):
        val = f(x)
        if (maximize and val > best_val) or ((not maximize) and val < best_val):
            best_val = val
            best_x = x
    return best_x

def ternary_search_float(low: float, high: float, f: Callable[[float], float], maximize: bool = True, iterations: int = 100) -> float:
    """在浮点区间上三分，迭代 iterations 次返回近似最优点。"""
    for _ in range(iterations):
        m1 = low + (high - low) / 3
        m2 = high - (high - low) / 3
        if maximize:
            if f(m1) < f(m2):
                low = m1
            else:
                high = m2
        else:
            if f(m1) > f(m2):
                low = m1
            else:
                high = m2
    return (low + high) / 2

# --------------------------
# 3. 双指针（有序数组双端收缩）
# --------------------------
def two_sum_exists_sorted(nums: List[int], target: int) -> bool:
    """有序数组中是否存在一对和为 target（O(n)）。"""
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return True
        if s < target:
            i += 1
        else:
            j -= 1
    return False

# --------------------------
# 4. 滑动窗口（可变长，k 种字符）
# --------------------------
def longest_substring_k_distinct(s: str, k: int) -> int:
    """返回最多包含 k 种不同字符的最长子串长度。"""
    if k <= 0:
        return 0
    count = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        count[ch] = count.get(ch, 0) + 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best

# --------------------------
# 5. 单调栈（前/后一个更小/更大元素）
# --------------------------
def next_smaller_elements(nums: List[int]) -> List[int]:
    """返回每个位置右侧第一个更小元素的下标，若不存在为 -1。"""
    res = [-1] * len(nums)
    stack = []  # 递增栈，存下标
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] > x:
            idx = stack.pop()
            res[idx] = i
        stack.append(i)
    return res

def largest_rectangle_area(heights: List[int]) -> int:
    """直方图最大矩形（单调栈标准题）。"""
    stack = []  # 存递增高度的下标
    max_area = 0
    heights.append(0)
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            width = i - left - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    heights.pop()
    return max_area

# --------------------------
# 6. 单调队列（滑窗最值 O(n)）
# --------------------------
def sliding_window_max(nums: List[int], k: int) -> List[int]:
    """每个长度为 k 的窗口的最大值。"""
    if k <= 0:
        return []
    dq = deque()  # 存下标，维护从大到小
    res = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i + 1 >= k:
            res.append(nums[dq[0]])
    return res


# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    # 二分答案示例：sqrt 上取整
    import math
    n = 26
    ans = binary_search_answer(0, n, lambda x: x * x >= n)
    print("ceil(sqrt(26)):", ans)

    # 三分示例：抛物线最大值点（整数）
    f = lambda x: -(x - 3) * (x - 3) + 5
    print("ternary integer argmax:", ternary_search_integer(-10, 10, f, maximize=True))

    # 双指针
    print("two sum exists:", two_sum_exists_sorted([1, 2, 3, 5, 8, 13], 18))

    # 滑动窗口
    print("longest k distinct:", longest_substring_k_distinct("eceba", 2))

    # 单调栈
    print("next smaller:", next_smaller_elements([2, 1, 2, 4, 3]))
    print("largest rectangle:", largest_rectangle_area([2, 1, 5, 6, 2, 3]))

    # 单调队列
    print("sliding max:", sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))


