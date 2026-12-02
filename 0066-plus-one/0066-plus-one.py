class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        d=""
        for i in digits:
            d= d+ str(i)
        d=str(int(d)+1)
        return [int(i) for i in d]