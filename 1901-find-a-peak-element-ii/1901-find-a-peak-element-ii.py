class Solution(object):
    def findPeakGrid(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        m, n = len(mat), len(mat[0])
        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            row = max(range(m), key=lambda r: mat[r][mid])

            if mid > 0 and mat[row][mid - 1] > mat[row][mid]:
                right = mid - 1
            elif mid < n - 1 and mat[row][mid + 1] > mat[row][mid]:
                left = mid + 1
            else:
                return [row, mid]