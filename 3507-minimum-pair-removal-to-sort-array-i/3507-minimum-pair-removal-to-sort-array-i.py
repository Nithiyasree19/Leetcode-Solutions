class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        ans = 0

        while any(nums[i] > nums[i + 1] for i in range(len(nums) - 1)):
            i = min(range(len(nums) - 1),
                    key=lambda j: nums[j] + nums[j + 1])

            nums[i:i + 2] = [nums[i] + nums[i + 1]]
            ans += 1

        return ans