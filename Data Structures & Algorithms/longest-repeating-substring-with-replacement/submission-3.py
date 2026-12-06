class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s: 
            return 0
        res = 0
        l = 0
        count = {} # in window
        for r in range(len(s)):
            window_size = r - l + 1
            count[s[r]] = count.get(s[r], 0) + 1
            if window_size - max(count.values()) > k:
                count[s[l]] = count.get(s[l]) - 1
                l += 1
                window_size -= 1
            res = max(res, window_size)
        return res




            
            


            













        # if not s:
        #     return 0

        # count = {}
        # l = 0
        # res = 0
        # for r in range(len(s)):
        #     count[s[r]] = count.get(s[r],0) + 1
        #     while (r - l + 1) - max(count.values()) > k:
        #         count[s[l]] -= 1 
        #         l += 1
        #     res = max(res, r - l + 1)
        # return res
                



        