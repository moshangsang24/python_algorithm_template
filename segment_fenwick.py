# ==========================
# 线段树 & 树状数组模板
# 支持：区间和、单点更新
# ==========================

# --------------------------
# 1. 树状数组 (Fenwick Tree)
# --------------------------
class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def query(self, i):
        res = 0
        while i > 0:
            res += self.tree[i]
            i -= i & -i
        return res

    def range_query(self, l, r):
        return self.query(r) - self.query(l - 1)

# --------------------------
# 2. 线段树 (Segment Tree)
# --------------------------
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(arr, 1, 0, self.n - 1)

    def build(self, arr, idx, l, r):
        if l == r:
            self.tree[idx] = arr[l]
            return
        mid = (l + r) // 2
        self.build(arr, idx * 2, l, mid)
        self.build(arr, idx * 2 + 1, mid + 1, r)
        self.tree[idx] = self.tree[idx * 2] + self.tree[idx * 2 + 1]

    def update(self, idx, l, r, pos, val):
        if l == r:
            self.tree[idx] = val
            return
        mid = (l + r) // 2
        if pos <= mid:
            self.update(idx * 2, l, mid, pos, val)
        else:
            self.update(idx * 2 + 1, mid + 1, r, pos, val)
        self.tree[idx] = self.tree[idx * 2] + self.tree[idx * 2 + 1]

    def query(self, idx, l, r, ql, qr):
        if ql <= l and r <= qr:
            return self.tree[idx]
        if r < ql or l > qr:
            return 0
        mid = (l + r) // 2
        return self.query(idx * 2, l, mid, ql, qr) + self.query(idx * 2 + 1, mid + 1, r, ql, qr)

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    print("Fenwick Tree:")
    ft = FenwickTree(5)
    ft.update(1, 2)
    ft.update(2, 3)
    ft.update(3, 4)
    print(ft.range_query(1, 3))  # 9

    print("Segment Tree:")
    arr = [1, 2, 3, 4, 5]
    st = SegmentTree(arr)
    print(st.query(1, 0, len(arr) - 1, 1, 3))  # 9
    st.update(1, 0, len(arr) - 1, 2, 10)
    print(st.query(1, 0, len(arr) - 1, 1, 3))  # 16
