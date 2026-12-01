from collections import deque
class Solution(object):
    def isBipartite(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: bool
        """

        color = [0] * len(graph)

        for i in range(len(graph)):
            if color[i]:
                continue

            color[i] = 1
            q = deque([i])

            while q:
                node = q.popleft()

                for nei in graph[node]:
                    if color[nei] == 0:
                        color[nei] = -color[node]
                        q.append(nei)
                    elif color[nei] == color[node]:
                        return False

        return True