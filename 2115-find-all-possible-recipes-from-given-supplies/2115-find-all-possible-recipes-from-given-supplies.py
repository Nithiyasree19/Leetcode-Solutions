from collections import defaultdict, deque
class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        graph = defaultdict(list)
        indegree = {}

        for recipe, items in zip(recipes, ingredients):
            indegree[recipe] = len(items)

            for item in items:
                graph[item].append(recipe)

        queue = deque(supplies)
        result = []

        while queue:
            item = queue.popleft()

            for recipe in graph[item]:
                indegree[recipe] -= 1

                if indegree[recipe] == 0:
                    result.append(recipe)
                    queue.append(recipe)

        return result