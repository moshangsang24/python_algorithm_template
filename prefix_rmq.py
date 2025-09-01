# ==========================
# 前缀和 / 差分 / 二维前缀和 / RMQ / Disjoint Sparse Table
# ==========================

from typing import List, Callable

# --------------------------
# 1. 前缀和（一维）
# --------------------------
def build_prefix_sum(arr: List[int]) -> List[int]:
    """prefix[i] 表示 arr[0..i-1] 的和，长度为 n+1。"""
    n = len(arr)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix

def range_sum(prefix: List[int], l: int, r: int) -> int:
    """返回 arr[l..r] 的和（闭区间）。"""
    return prefix[r + 1] - prefix[l]

# --------------------------
# 2. 差分（一维）
# --------------------------
class DifferenceArray:
    def __init__(self, arr: List[int]):
        n = len(arr)
        self.diff = [0] * (n + 1)
        self.diff[0] = arr[0]
        for i in range(1, n):
            self.diff[i] = arr[i] - arr[i - 1]

    def range_add(self, l: int, r: int, delta: int) -> None:
        self.diff[l] += delta
        self.diff[r + 1] -= delta

    def result(self) -> List[int]:
        res = []
        cur = 0
        for d in self.diff[:-1]:
            cur += d
            res.append(cur)
        return res

# --------------------------
# 3. 二维前缀和
# --------------------------
def build_prefix_sum_2d(mat: List[List[int]]) -> List[List[int]]:
    """prefix[i+1][j+1] = 矩阵 (0..i, 0..j) 的和。"""
    if not mat or not mat[0]:
        return [[0]]
    n, m = len(mat), len(mat[0])
    pref = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        row_sum = 0
        for j in range(1, m + 1):
            row_sum += mat[i - 1][j - 1]
            pref[i][j] = pref[i - 1][j] + row_sum
    return pref

def range_sum_2d(pref: List[List[int]], x1: int, y1: int, x2: int, y2: int) -> int:
    """返回子矩形 [(x1,y1)..(x2,y2)] 的和（闭区间，0-based）。"""
    return pref[x2 + 1][y2 + 1] - pref[x1][y2 + 1] - pref[x2 + 1][y1] + pref[x1][y1]

# --------------------------
# 4. Sparse Table（RMQ，幂等运算）
# --------------------------
class SparseTable:
    def __init__(self, arr: List[int], op: Callable[[int, int], int] = min):
        self.n = len(arr)
        self.K = (self.n).bit_length()
        self.op = op
        self.st = [[0] * self.n for _ in range(self.K)]
        self.st[0] = arr[:]
        j = 1
        while (1 << j) <= self.n:
            i = 0
            while i + (1 << j) <= self.n:
                self.st[j][i] = op(self.st[j - 1][i], self.st[j - 1][i + (1 << (j - 1))])
                i += 1
            j += 1

    def query(self, l: int, r: int) -> int:
        """闭区间 RMQ，幂等运算（min/max/gcd）。"""
        k = (r - l + 1).bit_length() - 1
        return self.op(self.st[k][l], self.st[k][r - (1 << k) + 1])

# --------------------------
# 5. Disjoint Sparse Table（DST，静态 RMQ）
# --------------------------
class DisjointSparseTable:
    def __init__(self, arr: List[int], op: Callable[[int, int], int] = min):
        """支持幂等结合运算（min/max/gcd 等），静态区间查询 O(1)。"""
        self.op = op
        self.n = len(arr)
        self.K = max(1, (self.n - 1).bit_length())
        self.table = [[0] * self.n for _ in range(self.K)]
        self.table[0] = arr[:]
        for k in range(1, self.K):
            step = 1 << k
            half = step >> 1
            for center in range(half, self.n, step):
                # 左半部分（含 center）从 center 向左的前缀聚合
                self.table[k][center] = arr[center]
                for i in range(center - 1, center - half - 1, -1):
                    if i < 0:
                        break
                    self.table[k][i] = op(arr[i], self.table[k][i + 1])
                # 右半部分（含 center+1）从 center+1 向右的前缀聚合
                if center + 1 < self.n:
                    self.table[k][center + 1] = arr[center + 1]
                    for i in range(center + 2, min(center + half + 1, self.n)):
                        self.table[k][i] = op(self.table[k][i - 1], arr[i])

    def query(self, l: int, r: int) -> int:
        if l == r:
            return self.table[0][l]
        k = (l ^ r).bit_length() - 1
        return self.op(self.table[k][l], self.table[k][r])


# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    arr = [1, 3, -2, 8, 5, 7]
    pref = build_prefix_sum(arr)
    print("range sum [1,4]:", range_sum(pref, 1, 4))

    diff = DifferenceArray(arr)
    diff.range_add(1, 3, 10)
    print("diff result:", diff.result())

    mat = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    pref2 = build_prefix_sum_2d(mat)
    print("sum (1,1)-(2,2):", range_sum_2d(pref2, 1, 1, 2, 2))

    st = SparseTable(arr, min)
    print("ST min [1,4]:", st.query(1, 4))

    dst = DisjointSparseTable(arr, min)
    print("DST min [1,4]:", dst.query(1, 4))


