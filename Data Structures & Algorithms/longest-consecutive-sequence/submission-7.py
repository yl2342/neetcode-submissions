class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # hash map store the length of sequence
        # mp[x] = the length of the consecutive run that has x as one of its endpoints. It is only guaranteed correct when x is the leftmost or rightmost number of a run.
        mp = defaultdict(int)
        longest = 0 # careful for empty list
        for num in nums:
            if not mp[num]:
                L = mp[num - 1]
                R = mp[num + 1]
                mp[num] = mp[num - 1] + mp[num + 1] + 1
                # updates the left end of the merged run. I
                mp[num - L] = mp[num]
                mp[num + R] = mp[num]
                longest = max(longest, mp[num])
        return longest




        # # key is to identify the start:
        # # Once we identify such a starting number, we simply keep checking if num + 1, num + 2, … exist in the set and extend the streak as far as possible.
        # # A number is the start of a sequence if num - 1 is not in the set.
        # # This guarantees that each consecutive sequence is counted exactly once.
        # # for each time at the start 
        # numSet = set(nums)
        # longest = 0 # could be empty 
        # for num in numSet:
        #     if num - 1 not in numSet:
        #         # new start
        #         length = 1
        #         while num + length in numSet:
        #             length += 1
        #         longest = max(longest, length)
        # return longest

