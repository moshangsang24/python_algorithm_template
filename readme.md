## 算法竞赛 Python 模板库

面向竞赛/面试的常用数据结构与算法模板，便于直接查阅与复用。点击下列条目即可跳转到对应说明或源码。

### 快速索引
- **基础容器速查**: [basic_structures.py](./basic_structures.py) · [说明](#basic_structurespy)
- **内置库速查**: [common_funcs.py](./common_funcs.py) · [说明](#common_funcspy)
- **图论基础与遍历**: [graph.py](./graph.py) · [说明](#graphpy)
- **搜索通用模板**: [search.py](./search.py) · [说明](#searchpy)
- **最短路算法**: [shortest_path.py](./shortest_path.py) · [说明](#shortest_pathpy)
- **最小生成树**: [mst.py](./mst.py) · [说明](#mstpy)
- **树状数组/线段树**: [segment_fenwick.py](./segment_fenwick.py) · [说明](#segment_fenwickpy)
- **字符串算法**: [string_algorithms.py](./string_algorithms.py) · [说明](#string_algorithmspy)
- **树与LCA**: [tree.py](./tree.py) · [说明](#treepy)
- **并查集**: [union_find.py](./union_find.py) · [说明](#union_findpy)
- **数组技巧/双指针/单调结构**: [array_techniques.py](./array_techniques.py) · [说明](#array_techniquespy)
- **前缀和/差分/RMQ/DST**: [prefix_rmq.py](./prefix_rmq.py) · [说明](#prefix_rmqpy)
- **位运算/bitset 技巧**: [bit_ops.py](./bit_ops.py) · [说明](#bit_opspy)

---

### basic_structures.py
用途：Python 基础容器/算法常用写法速查，含栈/队列/双端队列/堆/字典/集合/排序等。
- **栈/队列/双端队列**: `list`/`collections.deque`/`queue.Queue`
- **优先队列(堆)**: `heapq` 小根堆与大根堆技巧
- **映射/计数**: `dict`、`defaultdict`、`Counter`
- **集合**: `set`
- **排序**: 原地 `list.sort`、`sorted`、多关键字排序

快速入口: [源码](./basic_structures.py)

### common_funcs.py
用途：Python 内置库在算法中的常用片段速查。
- **bisect**: 左/右边界、保持有序插入
- **itertools**: 排列、组合、笛卡尔积、累加、分组
- **functools**: `lru_cache` 记忆化、`cmp_to_key` 自定义排序
- **math**: `gcd`/`lcm`/`sqrt`/`ceil`/`floor`/`factorial`/`log2`
- **collections**: `deque(maxlen)`、`Counter`
- **heapq**: `nsmallest`/`nlargest`
- **string**: 字母/数字字符集

快速入口: [源码](./common_funcs.py)

### graph.py
用途：图的构建、遍历、拓扑排序。
- **存储**: `build_adj_list`（邻接表）、`build_adj_matrix`（邻接矩阵）、`MultiAdjList`
- **遍历**: `dfs_recursive`、`dfs_iterative`、`bfs`、`count_connected_components`
- **拓扑排序**: `topo_sort_kahn`（Kahn/BFS）、`topo_sort_dfs`

快速入口: [源码](./graph.py)

### search.py
用途：通用图/状态搜索模板集合。
- **DFS**: `dfs_recursive`、`dfs_iterative`
- **BFS**: `bfs`、`multi_source_bfs`、`bfs_shortest_path`（无权最短路路径）
- **双向BFS**: `bidirectional_bfs`（返回路径）
- **A***: `a_star(graph, start, goal, h)`（可插拔启发式）
- **IDDFS**: `iddfs`
- **回溯**: `backtrack` 典型排列模板

快速入口: [源码](./search.py)

### shortest_path.py
用途：加权图最短路模板。
- **Dijkstra(堆优化)**: `dijkstra(n, graph, start)`（非负权）
- **Bellman-Ford**: `bellman_ford(n, edges, start)`（可负边，检测负环）
- **SPFA**: `spfa(n, graph, start)`（队列优化，含负环检测）
- **Floyd-Warshall**: `floyd_warshall(n, matrix)`（多源最短路）

快速入口: [源码](./shortest_path.py)

### mst.py
用途：最小生成树（MST）。
- **Kruskal**: `kruskal(n, edges)`（内部含 `UnionFind`）
- **Prim(堆优化)**: `prim(n, graph)`

快速入口: [源码](./mst.py)

### segment_fenwick.py
用途：区间和/单点更新的数据结构模板。
- **树状数组(Fenwick Tree)**: `FenwickTree.update`、`query`、`range_query`
- **线段树(Segment Tree)**: `build`、`update`、`query`（以区间和为例）

快速入口: [源码](./segment_fenwick.py)

### string_algorithms.py
用途：字符串算法。
- **KMP**: `build_kmp_table`、`kmp_search`
- **Trie**: `Trie.insert`、`search`、`starts_with`

快速入口: [源码](./string_algorithms.py)

### tree.py
用途：二叉树与树上算法。
- **节点与构建**: `TreeNode`、`build_tree_from_level_order`、`build_tree_pre_in`
- **遍历**: `preorder`、`inorder_traversal`、`postorder`、`preorder_iter`、`inorder_iter`、`level_order`
- **性质**: `tree_diameter`（树的直径）
- **LCA(倍增)**: `LCA.add_edge`、`LCA.build`、`LCA.query`
- **DFS序/子树和**: `dfs_order_and_subtree_sum`

快速入口: [源码](./tree.py)

### union_find.py
用途：并查集（不相交集合）。
- **核心操作**: `find`（路径压缩）、`union`（按秩/合并大小）、`connected`、`get_size`

快速入口: [源码](./union_find.py)

---

提示：
- 点击“源码”可直接打开对应文件；点击各节标题可在本页内快速跳转。
- 模板均为最小可用实现，按需复制到题解文件并改造输入/输出。

### array_techniques.py
用途：数组与双指针/窗口/单调结构与最优化搜索。
- **二分答案**：`binary_search_answer`
- **三分**：`ternary_search_integer`、`ternary_search_float`
- **双指针**：`two_sum_exists_sorted`
- **滑动窗口**：`longest_substring_k_distinct`
- **单调栈**：`next_smaller_elements`、`largest_rectangle_area`
- **单调队列**：`sliding_window_max`

快速入口: [源码](./array_techniques.py)

### prefix_rmq.py
用途：和/差分/二维前缀与静态 RMQ。
- **前缀和**：`build_prefix_sum`、`range_sum`
- **差分**：`DifferenceArray`（区间加恢复）
- **二维前缀和**：`build_prefix_sum_2d`、`range_sum_2d`
- **Sparse Table**：`SparseTable.query`
- **Disjoint Sparse Table**：`DisjointSparseTable.query`

快速入口: [源码](./prefix_rmq.py)

### bit_ops.py
用途：位运算与 bitset 常用套路。
- **基础**：`lowbit`、`is_power_of_two`、`count_bits`
- **子集枚举**：`iterate_subsets`
- **bitset 操作**：集合与位集互转、位移等

快速入口: [源码](./bit_ops.py)


