class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_len, s2_len = len(s1), len(s2)
        if s1_len > s2_len:
            return False
        count_s1, window = {}, {}
        for c in s1:
            count_s1[c] = count_s1.get(c, 0) + 1
        need, have = len(count_s1), 0

        for r in range(s2_len):
            # right character add
            c_r = s2[r]
            window[c_r] = window.get(c_r, 0) + 1
            if c_r in count_s1 and window[c_r] == count_s1[c_r]:
                have += 1 
            
            # left character to remove/shrink
            if r >= s1_len:
                c_l = s2[r - s1_len]
                window[c_l] -=  1
                # onl decrease when  char c_l is met
                if c_l in count_s1 and window[c_l] + 1 == count_s1[c_l]:
                    have -= 1 
            if have == need:
                return True
        return False



            


        
















        # s1_len, s2_len = len(s1), len(s2)
        # if s1_len > s2_len:
        #     return False
        # # permutation: same character, same length/count , differnt order
        # s1_count = [0] * 26
        # window = [0] * 26
        # for i in range(s1_len):
        #     s1_count[ord(s1[i]) - ord("a")] += 1
        # # one pass: 
        # # window starts empty: a letter "matches" iff s1 doesn't use it
        # match = sum([1 if s1_count[i] == 0 else 0 for i in range(26)])
        # for r in range(s2_len):
        #     # right index 
        #     right_index = ord(s2[r]) - ord("a")
        #     window[right_index] += 1
        #     if window[right_index] == s1_count[right_index]:
        #         match += 1
        #     elif window[right_index] == s1_count[right_index] + 1:
        #         match -= 1

        #     # left index only update when r exceed the size of sq
        #     if r >= s1_len:
        #         left_index = ord(s2[r - s1_len]) - ord("a")
        #         window[left_index] -= 1
        #         if window[left_index] == s1_count[left_index]:
        #             match += 1
        #         elif window[left_index] == s1_count[left_index] - 1:
        #             match -= 1
        #     if match == 26:
        #         return True

        # return False


            




        
        
            
        
                
            


        