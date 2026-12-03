class Solution:
    def frequencySort(self, s: str) -> str:
        count = Counter(s)
        buckets = [[] for _ in range(len(s) + 1)]

        for ch, freq in count.items():
            buckets[freq].append(ch * freq)

        return ''.join(''.join(bucket) for bucket in buckets[::-1])