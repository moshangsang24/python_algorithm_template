# ==========================
# 最小生成树 (MST) 模板
# 包含：Kruskal + Prim
# ==========================

import heapq

# --------------------------
# Kruskal (并查集)
# --------------------------
class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n + 1)]
        self.rank = [0] * (n + 1)

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        return True

def kruskal(n, edges):
    """edges: [(w, u, v)]"""
    edges.sort()
    uf = UnionFind(n)
    mst_weight = 0
    count = 0
    for w, u, v in edges:
        if uf.union(u, v):
            mst_weight += w
            count += 1
            if count == n - 1:
                break
    return mst_weight if count == n - 1 else None

# --------------------------
# Prim (堆优化)
# --------------------------
def prim(n, graph):
    """graph: {u: [(v, w), ...]}"""
    visited = [False] * (n + 1)
    pq = [(0, 1)]  # 从1开始
    total_weight = 0
    edges_used = 0
    while pq:
        w, u = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        total_weight += w
        edges_used += 1
        for v, weight in graph[u]:
            if not visited[v]:
                heapq.heappush(pq, (weight, v))
    return total_weight if edges_used == n else None

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    n = 5
    edges = [(1, 1, 2), (2, 1, 3), (3, 2, 3), (4, 2, 4), (5, 3, 5), (1, 4, 5)]
    print("Kruskal MST:", kruskal(n, edges))

    graph = {i: [] for i in range(1, n + 1)}
    for w, u, v in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    print("Prim MST:", prim(n, graph))
