---
name: graph-algorithms
description: 图算法实现：DFS、BFS、Dijkstra最短路径、Union-Find。用于图遍历、路径查找、连通性分析。
compact: true
original_lines: 430
compressed_lines: 85
compression_ratio: 80%
---

# Graph Algorithms (精简版)

## 适用场景
- 图遍历（DFS、BFS）
- 最短路径查找（Dijkstra）
- 连通性分析（Union-Find）
- 依赖关系分析
- 代码调用链追踪

## 数据结构

```python
from typing import Dict, List, Set, Tuple
from collections import deque
import heapq

# 邻接表
Graph = Dict[int, List[int]]
WeightedGraph = Dict[int, List[Tuple[int, int]]]  # node -> [(neighbor, weight)]
```

## 核心算法

### 1. DFS - 深度优先搜索

```python
def dfs(graph: Graph, start: int) -> List[int]:
    """DFS遍历，时间O(V+E)，空间O(V)"""
    visited = set()
    result = []
    
    def explore(node):
        if node in visited:
            return
        visited.add(node)
        result.append(node)
        for neighbor in graph.get(node, []):
            explore(neighbor)
    
    explore(start)
    return result
```

### 2. BFS - 广度优先搜索

```python
def bfs(graph: Graph, start: int) -> List[int]:
    """BFS遍历，时间O(V+E)，空间O(V)"""
    visited = {start}
    queue = deque([start])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result
```

### 3. Dijkstra最短路径

```python
def dijkstra(graph: WeightedGraph, start: int) -> Dict[int, int]:
    """最短路径，时间O((V+E)logV)，空间O(V)"""
    distances = {start: 0}
    heap = [(0, start)]
    
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float('inf')):
            continue
        for neighbor, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbor, float('inf')):
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
    
    return distances
```

### 4. Union-Find

```python
class UnionFind:
    """并查集，时间O(α(n))每次操作"""
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True
```

## 使用示例

```python
# 创建图
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}

# DFS遍历
dfs_result = dfs(graph, 0)  # [0, 1, 3, 2]

# BFS遍历
bfs_result = bfs(graph, 0)  # [0, 1, 2, 3]

# 连通性检查
uf = UnionFind(4)
uf.union(0, 1)
uf.union(2, 3)
is_connected = uf.find(0) == uf.find(1)  # True
```

## 复杂度总结

| 算法 | 时间复杂度 | 空间复杂度 |
|------|-----------|-----------|
| DFS | O(V+E) | O(V) |
| BFS | O(V+E) | O(V) |
| Dijkstra | O((V+E)logV) | O(V) |
| Union-Find | O(α(n)) | O(V) |