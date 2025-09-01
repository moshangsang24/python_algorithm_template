# ==========================
# 最短路算法模板 (Python)
# 包含：
# 1. Dijkstra (堆优化)
# 2. Bellman-Ford
# 3. SPFA
# 4. Floyd-Warshall
# ==========================

import heapq
from collections import deque

# --------------------------
# 1. Dijkstra (堆优化)
# --------------------------
def dijkstra(n, graph, start):
    """n: 节点数，graph: 邻接表 {u: [(v, w), ...]}"""
    dist = [float('inf')] * (n + 1)
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

# --------------------------
# 2. Bellman-Ford
# --------------------------
def bellman_ford(n, edges, start):
    """edges: [(u, v, w)]"""
    dist = [float('inf')] * (n + 1)
    dist[start] = 0
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break
    # 检测负环
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            return None  # 有负环
    return dist

# --------------------------
# 3. SPFA (队列优化 Bellman-Ford)
# --------------------------
def spfa(n, graph, start):
    dist = [float('inf')] * (n + 1)
    in_queue = [False] * (n + 1)
    count = [0] * (n + 1)  # 检测负环
    dist[start] = 0
    queue = deque([start])
    in_queue[start] = True
    while queue:
        u = queue.popleft()
        in_queue[u] = False
        for v, w in graph[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                if not in_queue[v]:
                    queue.append(v)
                    in_queue[v] = True
                    count[v] += 1
                    if count[v] > n:  # 负环检测
                        return None
    return dist

# --------------------------
# 4. Floyd-Warshall (多源最短路)
# --------------------------
def floyd_warshall(n, matrix):
    """matrix: n+1 x n+1 的邻接矩阵，初始化时无边设为 inf"""
    dist = [row[:] for row in matrix]
    for k in range(1, n + 1):
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    n = 5
    edges = [(1, 2, 2), (1, 3, 4), (2, 3, 1), (2, 4, 7), (3, 5, 3), (4, 5, 1)]
    graph = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))
        # graph[v].append((u, w))  # 无向图可加

    print("Dijkstra:", dijkstra(n, graph, 1))
    print("Bellman-Ford:", bellman_ford(n, edges, 1))
    print("SPFA:", spfa(n, graph, 1))

    INF = float('inf')
    matrix = [[INF]*(n+1) for _ in range(n+1)]
    for i in range(1, n+1):
        matrix[i][i] = 0
    for u, v, w in edges:
        matrix[u][v] = w
    print("Floyd-Warshall:")
    dist_matrix = floyd_warshall(n, matrix)
    for row in dist_matrix[1:]:
        print(row[1:])
