class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_len, s2_len = len(s1), len(s2)
        if s1_len > s2_len:
            return False
        # permutation: same character, same length/count , differnt order
        s1_count = [0] * 26
        window = [0] * 26
        for i in range(s1_len):
            s1_count[ord(s1[i]) - ord("a")] += 1
        # one pass: 
        # window starts empty: a letter "matches" iff s1 doesn't use it
        match = sum([1 if s1_count[i] == 0 else 0 for i in range(26)])
        for r in range(s2_len):
            # right index 
            right_index = ord(s2[r]) - ord("a")
            window[right_index] += 1
            if window[right_index] == s1_count[right_index]:
                match += 1
            elif window[right_index] == s1_count[right_index] + 1:
                match -= 1

            # left index only update when r exceed the size of sq
            if r >= s1_len:
                left_index = ord(s2[r - s1_len]) - ord("a")
                window[left_index] -= 1
                if window[left_index] == s1_count[left_index]:
                    match += 1
                elif window[left_index] == s1_count[left_index] - 1:
                    match -= 1
            if match == 26:
                return True

        return False


            




        
        
            
        
                
            


        