# ==========================
# 图结构 & 遍历模板 (Python)
# ==========================

from collections import deque

# --------------------------
# 1. 图的存储结构
# --------------------------

# 1.1 邻接表 (常用)
def build_adj_list(n, edges, directed=False):
    """构建邻接表
    n: 节点数量 (1-based or 0-based)
    edges: [(u, v), ...]
    directed: 是否有向
    """
    graph = [[] for _ in range(n + 1)]
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
    return graph

# 1.2 邻接矩阵 (适用于稠密图)
def build_adj_matrix(n, edges, directed=False):
    matrix = [[0] * (n + 1) for _ in range(n + 1)]
    for u, v in edges:
        matrix[u][v] = 1
        if not directed:
            matrix[v][u] = 1
    return matrix

# 1.3 邻接多重表 (无向图删除边更方便)
class MultiAdjList:
    def __init__(self, n):
        self.graph = [[] for _ in range(n + 1)]

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def remove_edge(self, u, v):
        if v in self.graph[u]:
            self.graph[u].remove(v)
        if u in self.graph[v]:
            self.graph[v].remove(u)

# --------------------------
# 2. 遍历
# --------------------------

# 2.1 DFS (递归)
def dfs_recursive(graph, u, visited):
    visited[u] = True
    for v in graph[u]:
        if not visited[v]:
            dfs_recursive(graph, v, visited)

# 2.2 DFS (非递归)
def dfs_iterative(graph, start):
    visited = [False] * len(graph)
    stack = [start]
    order = []
    while stack:
        u = stack.pop()
        if not visited[u]:
            visited[u] = True
            order.append(u)
            for v in reversed(graph[u]):  # 保证与递归顺序一致
                if not visited[v]:
                    stack.append(v)
    return order

# 2.3 BFS
def bfs(graph, start):
    visited = [False] * len(graph)
    queue = deque([start])
    visited[start] = True
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            if not visited[v]:
                visited[v] = True
                queue.append(v)
    return order

# 2.4 统计无向图连通分量
def count_connected_components(graph):
    visited = [False] * len(graph)
    count = 0
    for u in range(1, len(graph)):
        if not visited[u]:
            dfs_recursive(graph, u, visited)
            count += 1
    return count

# --------------------------
# 3. 拓扑排序
# --------------------------

# 3.1 拓扑排序 (Kahn 算法 - BFS)
def topo_sort_kahn(n, graph):
    indegree = [0] * (n + 1)
    for u in range(1, n + 1):
        for v in graph[u]:
            indegree[v] += 1
    queue = deque([u for u in range(1, n + 1) if indegree[u] == 0])
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return order  # 如果长度 < n，有环

# 3.2 拓扑排序 (DFS)
def topo_sort_dfs(n, graph):
    visited = [False] * (n + 1)
    stack = []
    def dfs(u):
        visited[u] = True
        for v in graph[u]:
            if not visited[v]:
                dfs(v)
        stack.append(u)
    for u in range(1, n + 1):
        if not visited[u]:
            dfs(u)
    return stack[::-1]

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    n = 6
    edges = [(1, 2), (1, 3), (3, 4), (2, 4), (4, 5), (5, 6)]
    graph = build_adj_list(n, edges, directed=True)
    print("BFS from 1:", bfs(graph, 1))
    print("DFS iterative from 1:", dfs_iterative(graph, 1))
    print("拓扑排序 (Kahn):", topo_sort_kahn(n, graph))
    print("拓扑排序 (DFS):", topo_sort_dfs(n, graph))
