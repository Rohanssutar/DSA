# 1. Create a graph
edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("C", "E")
]

graph = {}

for u, v in edges:
    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []
    graph[u].append(v)
    graph[v].append(u)

print(graph)


# 2. Iterative BFS
from collections import deque

def bfs(graph, node):
    visited = set()
    queue = deque([node])

    while queue:
        new_node = queue.popleft()
        if new_node not in visited:
            visited.add(new_node)
            print(new_node)

        for nei_node in graph[new_node]:
            if nei_node not in visited:
                queue.append(nei_node)

bfs(graph, 'A')


# 3. Recursive BFS
def bfs(graph, queue, visited):
    if not queue:
        return

    node = queue.popleft()
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

    bfs(graph, queue, visited)

visited = set()
visited.add('A')
queue = deque(['A'])

bfs(graph, queue, visited)


# 4. Iterative DFS
def dfs(graph, node):
    visited = set()
    stack = [node]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            print(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)

dfs(graph, 'A')


# 5. Recursive DFS
def dfs(graph, node, visited):
    if node in visited:
        return
    visited.add(node)
    print(node, end="")
    print()

    for neighbor in graph[node]:
        dfs(graph, neighbor, visited)

visited = set()
dfs(graph, 'A', visited)


# 6. Find if Path Exists in Graph
n = 6
edges = [
    [0, 1],
    [0, 2],
    [3, 5],
    [5, 4],
    [4, 3]
]

source = 0
destination = 2

def validPath(n, edges, source, destination):
    graph = {}
    for u, v in edges:
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []

        graph[u].append(v)
        graph[v].append(u)

    if source == destination:
        return True

    visited = set()
    queue = deque([source])

    while queue:
        node = queue.popleft()
        if node == destination:
            return True

        for neighbor in graph[node]:    
            if neighbor not in visited:
                queue.append(neighbor)
    return False

print(validPath(n, edges, source, destination))


# 1. Build an adjacency list
edges = [
     (0, 1),
     (0, 2),
     (1, 3),
     (2, 3)
 ]

graph = {}
for source, destination in edges:
    if source not in graph:
        graph[source] = []
    if destination not in graph:
        graph[destination] = []

    graph[source].append(destination)
    graph[destination].append(source)

print(graph)


# 2. Count the vertices and edges
def degree(graph, vertex):
    return len(graph[vertex])
    
print(degree(graph, vertex=0))


# 3. Count the total vertices and edges
def total(graph, vertex):
    edges = 0
    vertices = len(graph)

    for vertex in graph:
        edges += len(graph[vertex])
    
    total = edges // 2
    return total, vertices

print(total(graph, vertex=0))


# 4. DFS Traversal
def dfs(graph, node):
    visited_node = set()
    stack = [node]
    result = []

    while stack:
        node = stack.pop()
        if node not in visited_node:
            visited_node.add(node)
            result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited_node:
                stack.append(neighbor)
    return result
print(dfs(graph, 0))   


# 5. BFS traversal
def bfs(graph, node):
    visited = set()
    queue = [node]
    result = []

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

    return result

print(bfs(graph, 0))


# 6. BFS Traversal
from collections import deque
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5],
    3: [1],
    4: [1],
    5: [2]
}

def bfs(graph, node):
    visited = {node}
    queue = deque([node])
    result = [] 

    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result

print(bfs(graph, 0))


# 7. Count connected components
graph = {
    0: [1],
    1: [0],
    2: [3],
    3: [2],
    4: []
}

def count_components(graph):
    visited = set()
    count = 0

    def dfs(graph, node, visited):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(graph, neighbor, visited)

    for node in graph:
        if node not in visited:
            count += 1
            dfs(graph, node, visited)
    return count

print("C",count_components(graph))


# 8. Find a path between two vertices
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1, 5],
    4: [2],
    5: [3]
}

def has_Path(graph, start, target):
    visited = {start}
    stack = [start]

    while stack:
        node = stack.pop()

        if node == target:
            return True
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return False

print(has_Path(graph, 0, 5))
print(has_Path(graph, 0, 4))
print(has_Path(graph, 4, 5))


# 9. Shortest path
def shortest_path(graph, start, end):
    visited = {start}
    parent = {start: None}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        
        if node == end:
            result = []
            while node is not None:
                result.append(node)
                node = parent[node]
            return result [::-1]

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)
    return []

print(shortest_path(graph, 0, 5))


# 10. Detect cycle in a graph
graph = {
    0: [1],
    1: [0],
    2: [1],
    3: []
}

def has_cycle(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True

        return False

    for node in graph:
        if node not in visited:
            if dfs(node, None):
                return True

    return False
print(has_cycle(graph))