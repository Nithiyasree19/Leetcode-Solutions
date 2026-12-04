class Solution(object):
    def discountPrices(self, sentence, discount):
        """
        :type sentence: str
        :type discount: int
        :rtype: str
        """
        ans = []

        for word in sentence.split():
            if word.startswith('$') and word[1:].isdigit():
                cents = int(word[1:]) * (100 - discount)
                word = '$' + str(cents // 100) + '.' + str(cents % 100).zfill(2)

            ans.append(word)

        return ' '.join(ans)