# ==============================
# 11. Python 内置常用库速查 (算法竞赛常用)
# ==============================

# --- bisect (二分查找) ---
import bisect
arr = [1, 2, 4, 4, 5]
pos = bisect.bisect_left(arr, 4)   # 左边界 (第一个 >= 4 的位置)
print("bisect_left:", pos)         # 输出 2
pos = bisect.bisect_right(arr, 4)  # 右边界 (第一个 > 4 的位置)
print("bisect_right:", pos)        # 输出 4
# 插入保持有序
bisect.insort(arr, 3)
print("插入后 arr:", arr)

# --- itertools (组合工具) ---
import itertools
nums = [1, 2, 3]
print("全排列:", list(itertools.permutations(nums)))    # 排列
print("组合:", list(itertools.combinations(nums, 2)))  # 组合
print("笛卡尔积:", list(itertools.product(nums, repeat=2)))  # 笛卡尔积
print("无限计数:", list(itertools.islice(itertools.count(10, 2), 5)))  # 从10开始，每次+2，取5个
print("累加:", list(itertools.accumulate(nums)))        # 前缀和
print("分组:", [(k, list(g)) for k, g in itertools.groupby("aaabbc")]) # 按字符分组

# --- functools (函数工具) ---
import functools
@functools.lru_cache(maxsize=None)   # 记忆化递归
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
print("fib(10):", fib(10))

# 比较器转 key
arr = [(1, 2), (1, 1), (2, 0)]
arr.sort(key=functools.cmp_to_key(lambda a, b: a[1]-b[1]))
print("自定义排序:", arr)

# --- math (数学函数) ---
import math
print("gcd(12, 18):", math.gcd(12, 18))
print("lcm(12, 18):", math.lcm(12, 18))
print("sqrt(16):", math.sqrt(16))
print("ceil(2.3):", math.ceil(2.3))
print("floor(2.7):", math.floor(2.7))
print("factorial(5):", math.factorial(5))
print("log2(8):", math.log2(8))
print("pi:", math.pi)

# --- collections (再补几个) ---
from collections import deque, Counter, defaultdict
dq = deque(maxlen=3)  # 固定长度队列
dq.extend([1, 2, 3, 4])
print("固定长度 deque:", dq)

cnt = Counter("aabbbccc")
print("Counter 最多元素:", cnt.most_common(2))

# --- heapq 小技巧 ---
import heapq
arr = [5, 1, 3, 2]
print("最小3个:", heapq.nsmallest(3, arr))
print("最大2个:", heapq.nlargest(2, arr))

# --- string (字符集工具) ---
import string
print("小写字母:", string.ascii_lowercase)
print("大写字母:", string.ascii_uppercase)
print("数字字符:", string.digits)
