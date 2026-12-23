import heapq

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 5)],
    "D": [("B", 1), ("C", 5)]
}

def djikstra(graph, source):
    dist = {node: float("inf") for node in graph}
    dist[source] = 0

    min_heap = [(0, source)]

    while min_heap:
        curr_dist, node = heapq.heappop(min_heap)

        if curr_dist > dist[node]:
            continue

        for neighbour, weight in graph[node]:
            new_dist = curr_dist + weight

            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                heapq.heappush(
                    min_heap, (new_dist, neighbour)
                )
    return dist

print(djikstra(graph, "A"))


n = 4
edges = [
    [0, 1, 4],
    [0, 2, 2],
    [1, 2, 1],
    [1, 3, 5],
    [2, 3, 1]
]

src = 0
dst = 3

graph = {}
for u, v, w in edges:
    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []

    graph[u].append((v, w))
    graph[v].append((u, w))

def djikstra(graph, source, target):
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    min_heap = [(0, source)]

    while min_heap:
            curr_dist, node = heapq.heappop(min_heap)
    
            if curr_dist > dist[node]:
                continue
            if node == target:
                return curr_dist
            
            for neighbour, weight in graph[node]:
                new_dist = curr_dist + weight
                if new_dist < dist[neighbour]:
                    dist[neighbour] = new_dist
                    heapq.heappush(min_heap, (new_dist, neighbour))
    return -1

print(djikstra(graph, 0, 3))
