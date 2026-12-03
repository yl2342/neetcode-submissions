class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort
        # count = {}
        # for num in nums:
        #     count[num] = count.get(num, 0) + 1
        # re



        # use maxheap
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
            # count[num] += 1 if count = defaultdict(int)
        maxheap = []
        for num, freq in count.items():
            # nlogk
            heapq.heappush(maxheap, (-freq, num))
        res = []
        for _ in range(k):
            res.append(heapq.heappop(maxheap)[1])
        return res

        