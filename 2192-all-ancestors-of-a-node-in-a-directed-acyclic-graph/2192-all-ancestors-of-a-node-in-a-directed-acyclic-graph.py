class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[v].append(u)

        ans = []

        for i in range(n):
            visited = set()
            stack = graph[i][:]

            while stack:
                node = stack.pop()

                if node not in visited:
                    visited.add(node)
                    stack.extend(graph[node])

            ans.append(sorted(visited))

        return ans