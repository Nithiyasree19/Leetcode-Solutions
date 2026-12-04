class Solution(object):
    def simplifiedFractions(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        ans = []

        for d in range(2, n + 1):
            for num in range(1, d):
                if gcd(num, d) == 1:
                    ans.append(str(num) + "/" + str(d))

        return ans
