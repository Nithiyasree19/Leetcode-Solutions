class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:

        ranks = {}
        for i, s in enumerate(sorted(score, reverse=True)):
            ranks[s] = ["Gold Medal", "Silver Medal", "Bronze Medal"][i] if i < 3 else str(i + 1)

        return [ranks[s] for s in score]