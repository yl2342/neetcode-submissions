class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "" or s == "":
            return ""
        # window character and count should cover t
        # case sensitive: use hash map
        window, count_t = {}, {}
        for c in t:
            count_t[c] = count_t.get(c, 0) + 1 
        have, need = 0 , len(count_t)
        res_pts = [-1, -1] # store l, r pointer
        res_len = len(s) + 1
        l = 0
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1 
            if s[r] in count_t and window[s[r]] == count_t[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) < res_len:
                    res_len = r - l + 1
                    res_pts = [l, r]

                window[s[l]] -= 1
                if s[l] in count_t and window[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        l_res, r_res = res_pts
        return s[l_res : r_res + 1] if res_len != len(s) + 1 else ""
        


        
        
            

        