class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k from 1 to max(h):
        l, r = 1 , max(piles)
        res = r # max k
        while l <= r:
            k = l + (r - l) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
            if hours > h:
                l = k + 1 # acclerate, faster, k bigger
            else:
                # k can be smaller
                res = k
                r = k - 1
        return res

        

                
        
            
    


        