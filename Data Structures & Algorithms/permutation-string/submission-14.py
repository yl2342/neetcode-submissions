class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_len, s2_len = len(s1), len(s2)
        if s1_len > s2_len:
            return False
        # permutation: same character, same length/count , differnt order
        s1_count = [0] * 26
        s2_count = [0] * 26
        for i in range(s1_len):
            s1_count[ord(s1[i]) - ord("a")] += 1
            s2_count[ord(s2[i]) - ord("a")] += 1
        # construct match flag
        match = 0
        for i in range(26):
            match += (1 if s1_count[i] == s2_count[i] else 0)

        # l = 0
        for r in range(s1_len, s2_len):
            if match == 26:
                return True
            # right index 
            right_index = ord(s2[r]) - ord("a")
            s2_count[right_index] += 1
            if s2_count[right_index] == s1_count[right_index]:
                match += 1
            elif s2_count[right_index] == s1_count[right_index] + 1:
                match -= 1
            # left index 
            left_index = ord(s2[r - s1_len]) - ord("a")
            s2_count[left_index] -= 1
            if s2_count[left_index] == s1_count[left_index]:
                match += 1
            elif s2_count[left_index] == s1_count[left_index] - 1:
                match -= 1
        return match == 26


            




        
        
            
        
                
            


        