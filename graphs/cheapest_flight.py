import heapq
from collections import defaultdict

n = 4
flights = [
    [0,1,100],
    [1,2,100],
    [2,0,100],
    [1,3,600],
    [2,3,200]
    ]
src = 0
dst = 3
k = 1

def cheapest(n, flights, src, dst, k):
    graph = defaultdict(list)

    for u, v, price in flights:
        graph[u].append((v, price))

    min_heap = [(0, src, 0)]

    while min_heap:
        cost, city, edges_used = heapq.heappop(min_heap)

        if city == dst:
            return cost

        if edges_used <= k:
            for nei, price in graph[city]:
                heapq.heappush(
                    min_heap,
                    (cost + price, nei, edges_used + 1)
                )
    return -1

print(cheapest(n, flights, src, dst, k))