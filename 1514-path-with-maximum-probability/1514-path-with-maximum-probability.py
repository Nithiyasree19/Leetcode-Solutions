import heapq
from collections import defaultdict

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        graph = defaultdict(list)

        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = [0.0] * n
        prob[start] = 1.0
        heap = [(-1.0, start)]

        while heap:
            p, node = heapq.heappop(heap)
            p = -p

            if node == end:
                return p

            if p < prob[node]:
                continue

            for nei, edge in graph[node]:
                new_prob = p * edge

                if new_prob > prob[nei]:
                    prob[nei] = new_prob
                    heapq.heappush(heap, (-new_prob, nei))

        return 0.0