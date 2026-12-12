class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = l + (r - l) // 2
            if nums[m] < nums[r]:
                # lower bound now be comes m 
                r = m
            else:
                # minim in the right half
                l = m + 1
        return nums[l]

                

        
        