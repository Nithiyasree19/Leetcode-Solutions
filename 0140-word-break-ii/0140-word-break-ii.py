class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)
        memo = {}
        def dfs(start):
            if start == len(s):
                return [""]
            if start in memo:
                return memo[start]
            res = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in words:
                    for suffix in dfs(end):
                        res.append(word + (" " + suffix if suffix else ""))
            memo[start] = res
            return res
        return dfs(0)