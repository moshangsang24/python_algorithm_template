"""
基础数据结构模板 (Python)
包含：
- 栈 (list)
- 队列 (collections.deque / queue.Queue)
- 双端队列 (collections.deque)
- 优先队列 (heapq)
- 字典 (dict, defaultdict, Counter)
- 集合 (set)
"""

# ==============================
# 1. 栈 (Stack) - 使用 list
# ==============================
stack = []
stack.append(1)        # 压栈
stack.append(2)
x = stack.pop()        # 弹栈（从尾部，O(1)）
print("栈顶元素:", x)
print("当前栈:", stack)

# ==============================
# 2. 队列 (Queue)
# ==============================
from collections import deque

# ---- 使用 deque 实现队列 ----
queue = deque()
queue.append(1)         # 入队
queue.append(2)
x = queue.popleft()     # 出队（从左侧，O(1)）
print("队头元素:", x)
print("当前队列:", queue)

# ---- 使用 queue.Queue (线程安全) ----
from queue import Queue
q = Queue()
q.put(1)                # 入队
q.put(2)
x = q.get()             # 出队
print("Queue 出队:", x)

# ==============================
# 3. 双端队列 (Deque)
# ==============================
dq = deque([1, 2, 3])
dq.append(4)            # 右侧添加
dq.appendleft(0)        # 左侧添加
x = dq.pop()            # 右侧弹出
y = dq.popleft()        # 左侧弹出
print("双端队列:", dq)

# ==============================
# 4. 优先队列 (Heap) - 小根堆
# ==============================
import heapq
heap = []
heapq.heappush(heap, 3)     # 入堆
heapq.heappush(heap, 1)
heapq.heappush(heap, 2)
x = heapq.heappop(heap)     # 弹出最小值
print("最小值:", x)
print("当前堆:", heap)

# ---- 大根堆技巧：存负数 ----
max_heap = []
heapq.heappush(max_heap, -3)
heapq.heappush(max_heap, -1)
heapq.heappush(max_heap, -2)
x = -heapq.heappop(max_heap)
print("大根堆最大值:", x)

# ==============================
# 5. 字典 & defaultdict & Counter
# ==============================
# 普通字典
d = {"a": 1, "b": 2}
d["c"] = 3
print("普通字典:", d)

# defaultdict（避免 KeyError）
from collections import defaultdict
dd = defaultdict(int)
dd["x"] += 1   # 默认值 0
print("defaultdict:", dd)

# Counter（计数器）
from collections import Counter
cnt = Counter("aabbbccc")
print("Counter:", cnt)
print("最多的元素:", cnt.most_common(1))

# ==============================
# 6. 集合 (set)
# ==============================
s = set()
s.add(1)
s.add(2)
print("集合:", s)
s.discard(2)    # 删除元素，不报错
print("删除后集合:", s)
print("是否存在:", 1 in s)

# ==============================
# 7. 排序
# ==============================
arr = [3, 1, 2]
arr.sort()                      # 原地排序
arr_sorted = sorted(arr, reverse=True)  # 返回新列表
print("升序:", arr)
print("降序:", arr_sorted)

# ==============================
# 8. 双关键字排序
# ==============================
pairs = [(1, 2), (2, 1), (1, 1)]
pairs.sort(key=lambda x: (x[0], -x[1]))   # 先按第1列升序，再按第2列降序
print("双关键字排序:", pairs)
