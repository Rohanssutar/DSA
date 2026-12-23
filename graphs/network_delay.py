import heapq

times = [
    [2,1,1],
    [2,3,1],
    [3,4,1]
]
n = 4
k = 2

graph = {}
for u, v, w in times:
    if u not in graph:
        graph[u] = []
    if v not in graph:
        graph[v] = []

    graph[u].append((v, w))

def djikstra(graph, source, k, n):
    dist = {node: float("inf") for node in range(1, n + 1)}
    dist[source] = 0
    min_heap = [(0, source)]

    while min_heap:
        curr_dist, node = heapq.heappop(min_heap)

        if curr_dist > dist[node]:
            continue
        # if node == target:
        #     return curr_dist

        for neighbour, weights in graph[node]:
            new_dist = curr_dist + weights

            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                heapq.heappush(min_heap, (new_dist, neighbour))
    max_dist = max(dist.values)
    return -1 if max_dist == float("inf") else max_dist

print(djikstra(graph, 2, 2, 4))