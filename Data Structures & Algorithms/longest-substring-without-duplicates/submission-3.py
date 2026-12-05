class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l = 0 # left pointer
        res = 0
        seen = set()
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            res = max(res, r - l + 1)
        return res

        # # store the last index of each character
        # last_index  = {}
        # for r in range(len(s)):
        #     if s[r] in last_index:
        #         l = max(last_index[s[r]] + 1, l)
        #     last_index[s[r]] = r
        #     res = max(res, r - l + 1)
        # return res
        

        


















        # if not s:
        #     return 0
        # cSet = set()
        # res = 0
        # l = 0
        # for r in range(len(s)):
        #     while s[r] in cSet:
        #         cSet.remove(s[l])
        #         l = l+1
        #     cSet.add(s[r])
        #     res = max(res, r-l+1)
        # return res


        

        