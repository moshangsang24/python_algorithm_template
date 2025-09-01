# ==========================
# 并查集 (Union-Find) 模板
# ==========================

class UnionFind:
    def __init__(self, n):
        """初始化并查集，n表示元素个数（1-based）"""
        self.parent = [i for i in range(n + 1)]
        self.rank = [0] * (n + 1)   # 按秩合并
        self.size = [1] * (n + 1)   # 每个集合的大小

    def find(self, x):
        """查找根节点（带路径压缩）"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        """合并两个集合，按秩优化"""
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        return True

    def connected(self, x, y):
        """判断是否在同一集合"""
        return self.find(x) == self.find(y)

    def get_size(self, x):
        """返回x所在集合的大小"""
        return self.size[self.find(x)]

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    uf = UnionFind(6)
    uf.union(1, 2)
    uf.union(2, 3)
    print("1和3是否连通:", uf.connected(1, 3))
    print("4和5是否连通:", uf.connected(4, 5))
    uf.union(4, 5)
    print("1所在集合大小:", uf.get_size(1))
    print("4所在集合大小:", uf.get_size(4))
