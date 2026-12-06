class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # deque storing indices of elements in decreasing order of their values.
        res = []
        q = deque() # sore index of num in decreasing order
        # l = 0
        for r in range(len(nums)):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            l = r - k + 1
            # ealiest largest
            if q[0] < l:
                q.popleft()
            
            # fixed window start
            if r >= k - 1:
                res.append(nums[q[0]])

        return res

        # q = deque()
        # # initialize q
        # for i in range(k):
        #     while q and nums[q[-1]] < nums[i]:
        #         q.pop()
        #     q.append(i)
        # res.append(nums[q[0]])
        # # l = 0
        # for r in range(k, len(nums)):
        #     while q and nums[q[-1]] < nums[r]:
        #         q.pop()
        #     q.append(r)
        #     l = r - k + 1
        #     if q[0] < l:
        #         q.popleft()
        #     res.append(nums[q[0]])
        # return res
            

            



        