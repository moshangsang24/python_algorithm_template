# ==========================
# 树结构 & 常用算法模板 (Python)
# ==========================

from collections import deque
import sys
sys.setrecursionlimit(10**7)

# --------------------------
# 1. 二叉树节点定义
# --------------------------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# --------------------------
# 2. 构建二叉树
# --------------------------

# 2.1 从层序数组构建二叉树 (None 表示空节点)
def build_tree_from_level_order(arr):
    if not arr or arr[0] is None:
        return None
    root = TreeNode(arr[0])
    queue = deque([root])
    i = 1
    while queue and i < len(arr):
        node = queue.popleft()
        if arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root

# 2.2 根据前序 + 中序构建二叉树
def build_tree_pre_in(preorder, inorder):
    if not preorder or not inorder:
        return None
    root_val = preorder[0]
    root = TreeNode(root_val)
    mid = inorder.index(root_val)
    root.left = build_tree_pre_in(preorder[1:1+mid], inorder[:mid])
    root.right = build_tree_pre_in(preorder[1+mid:], inorder[mid+1:])
    return root

# --------------------------
# 3. 遍历模板
# --------------------------

# 3.1 递归遍历
def preorder(root):  # 前序
    return [] if not root else [root.val] + preorder(root.left) + preorder(root.right)

def inorder_traversal(root):  # 中序
    return [] if not root else inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right)

def postorder(root):  # 后序
    return [] if not root else postorder(root.left) + postorder(root.right) + [root.val]

# 3.2 非递归遍历（迭代）
def preorder_iter(root):
    res, stack = [], []
    node = root
    while node or stack:
        while node:
            res.append(node.val)
            stack.append(node)
            node = node.left
        node = stack.pop()
        node = node.right
    return res

def inorder_iter(root):
    res, stack = [], []
    node = root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        res.append(node.val)
        node = node.right
    return res

# 3.3 层序遍历
def level_order(root):
    if not root:
        return []
    res, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        res.append(level)
    return res

# --------------------------
# 4. 树的直径（DFS）
# --------------------------
def tree_diameter(root):
    diameter = 0
    def dfs(node):
        nonlocal diameter
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        diameter = max(diameter, left + right)
        return max(left, right) + 1
    dfs(root)
    return diameter

# --------------------------
# 5. 最近公共祖先 LCA (倍增)
# --------------------------
class LCA:
    def __init__(self, n, root=1):
        self.LOG = 20
        self.n = n
        self.root = root
        self.graph = [[] for _ in range(n+1)]
        self.depth = [0]*(n+1)
        self.parent = [[-1]*(n+1) for _ in range(self.LOG)]

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def dfs(self, u, p):
        self.parent[0][u] = p
        for v in self.graph[u]:
            if v != p:
                self.depth[v] = self.depth[u] + 1
                self.dfs(v, u)

    def build(self):
        self.dfs(self.root, -1)
        for i in range(1, self.LOG):
            for v in range(1, self.n+1):
                if self.parent[i-1][v] != -1:
                    self.parent[i][v] = self.parent[i-1][self.parent[i-1][v]]

    def query(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        diff = self.depth[u] - self.depth[v]
        for i in range(self.LOG):
            if diff >> i & 1:
                u = self.parent[i][u]
        if u == v:
            return u
        for i in reversed(range(self.LOG)):
            if self.parent[i][u] != self.parent[i][v]:
                u = self.parent[i][u]
                v = self.parent[i][v]
        return self.parent[0][u]

# --------------------------
# 6. DFS序 & 子树和计算
# --------------------------
def dfs_order_and_subtree_sum(graph, root=1):
    n = len(graph)
    dfs_order = []
    subtree_sum = [0]*n
    def dfs(u, p):
        dfs_order.append(u)
        total = u
        for v in graph[u]:
            if v != p:
                total += dfs(v, u)
        subtree_sum[u] = total
        return total
    dfs(root, -1)
    return dfs_order, subtree_sum

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    # 构建树示例
    arr = [1, 2, 3, 4, 5, None, 6]
    root = build_tree_from_level_order(arr)
    print("前序遍历:", preorder(root))
    print("中序遍历:", inorder_traversal(root))
    print("后序遍历:", postorder(root))
    print("层序遍历:", level_order(root))
    print("树的直径:", tree_diameter(root))
