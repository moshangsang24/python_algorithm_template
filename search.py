# ==========================
# 搜索类算法模板
# 包含：DFS、BFS、双向BFS、A*、回溯、IDDFS
# ==========================

from collections import deque
import heapq

# --------------------------
# 1. DFS（递归 + 非递归）
# --------------------------
def dfs_recursive(graph, start, visited=None):
    """递归版 DFS"""
    if visited is None:
        visited = set()
    visited.add(start)
    print(start, end=' ')
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

def dfs_iterative(graph, start):
    """非递归版 DFS"""
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            print(node, end=' ')
            for neighbor in reversed(graph[node]):  # 保持与递归一致
                if neighbor not in visited:
                    stack.append(neighbor)

# --------------------------
# 2. BFS（单源 + 多源）
# --------------------------
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=' ')
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

def multi_source_bfs(graph, sources):
    visited = set(sources)
    queue = deque(sources)
    while queue:
        node = queue.popleft()
        print(node, end=' ')
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# --------------------------
# 3. BFS 最短路 (无权图)
# --------------------------
def bfs_shortest_path(graph, start, end):
    queue = deque([(start, [start])])
    visited = set([start])
    while queue:
        node, path = queue.popleft()
        if node == end:
            return path
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None

# --------------------------
# 4. 双向 BFS
# --------------------------
def bidirectional_bfs(graph, start, end):
    if start == end:
        return [start]
    front = {start}
    back = {end}
    front_queue = deque([(start, [start])])
    back_queue = deque([(end, [end])])
    visited_front = {start: [start]}
    visited_back = {end: [end]}
    while front_queue and back_queue:
        node_f, path_f = front_queue.popleft()
        for neighbor in graph[node_f]:
            if neighbor not in visited_front:
                visited_front[neighbor] = path_f + [neighbor]
                front_queue.append((neighbor, visited_front[neighbor]))
                if neighbor in visited_back:
                    return visited_front[neighbor] + visited_back[neighbor][::-1]

        node_b, path_b = back_queue.popleft()
        for neighbor in graph[node_b]:
            if neighbor not in visited_back:
                visited_back[neighbor] = path_b + [neighbor]
                back_queue.append((neighbor, visited_back[neighbor]))
                if neighbor in visited_front:
                    return visited_front[neighbor] + visited_back[neighbor][::-1]
    return None

# --------------------------
# 5. A* 搜索
# --------------------------
def a_star(graph, start, goal, h):
    """
    graph: {node: [(neighbor, cost), ...]}
    h: 启发式函数 h(node)
    """
    pq = [(h(start), 0, start, [start])]
    visited = set()
    while pq:
        f, g, node, path = heapq.heappop(pq)
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                new_g = g + cost
                heapq.heappush(pq, (new_g + h(neighbor), new_g, neighbor, path + [neighbor]))
    return None

# --------------------------
# 6. IDDFS（迭代加深 DFS）
# --------------------------
def iddfs(graph, start, goal, max_depth):
    def dls(node, depth, path):
        if depth == 0 and node == goal:
            return path
        if depth > 0:
            for neighbor in graph[node]:
                result = dls(neighbor, depth - 1, path + [neighbor])
                if result:
                    return result
        return None

    for depth in range(max_depth + 1):
        result = dls(start, depth, [start])
        if result:
            return result
    return None

# --------------------------
# 7. 回溯（典型模板）
# --------------------------
def backtrack(path, choices, result):
    if not choices:
        result.append(path[:])
        return
    for i, choice in enumerate(choices):
        path.append(choice)
        backtrack(path, choices[:i] + choices[i+1:], result)
        path.pop()

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }

    print("DFS (recursive):")
    dfs_recursive(graph, 'A')
    print("\nDFS (iterative):")
    dfs_iterative(graph, 'A')
    print("\nBFS:")
    bfs(graph, 'A')
    print("\nShortest Path (BFS):", bfs_shortest_path(graph, 'A', 'F'))

    print("\n回溯全排列:")
    res = []
    backtrack([], [1, 2, 3], res)
    print(res)
