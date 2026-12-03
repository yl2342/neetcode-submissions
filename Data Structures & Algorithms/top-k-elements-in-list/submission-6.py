class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ## bucket sort
        count = {}
        n = len(nums)
        for num in nums:
            count[num] = count.get(num, 0) + 1
        freqs = [[] for _ in range(n + 1)] # 0-n
        for num, cnt in count.items():
            freqs[cnt].append(num)
        res = []
        for i in range(n, 0, -1):
            # no number ever has freq of 0
            for num in freqs[i]:
                res.append(num)
                if len(res) == k:
                    return res






        ## use maxheap
        # count = {}
        # for num in nums:
        #     count[num] = count.get(num, 0) + 1
        #     # count[num] += 1 if count = defaultdict(int)
        # maxheap = []
        # for num, cnt in count.items():
        #     # nlogk
        #     heapq.heappush(maxheap, (-cnt, num))
        # res = []
        # for _ in range(k):
        #     res.append(heapq.heappop(maxheap)[1])
        # return res

        