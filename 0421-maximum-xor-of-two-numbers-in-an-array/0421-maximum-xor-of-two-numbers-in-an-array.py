class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        ans = 0
        mask = 0

        for bit in range(31, -1, -1):
            mask |= 1 << bit
            prefixes = {n & mask for n in nums}
            candidate = ans | (1 << bit)

            if any((candidate ^ p) in prefixes for p in prefixes):
                ans = candidate

        return ans