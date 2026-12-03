class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        maxheap = []
        for num, freq in count.items():
            heapq.heappush(maxheap, (-freq, num))
        res = []
        for _ in range(k):
            res.append(heapq.heappop(maxheap)[1])
        return res

        