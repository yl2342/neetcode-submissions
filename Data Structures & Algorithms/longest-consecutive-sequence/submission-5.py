class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # key is to identify the start:
        # Once we identify such a starting number, we simply keep checking if num + 1, num + 2, … exist in the set and extend the streak as far as possible.
        # A number is the start of a sequence if num - 1 is not in the set.
        # This guarantees that each consecutive sequence is counted exactly once.
        # for each time at the start 
        numSet = set(nums)
        longest = 0
        for num in numSet:
            if num - 1 not in numSet:
                # new start
                length = 1
                while num + length in numSet:
                    length += 1
                longest = max(longest, length)
        return longest

