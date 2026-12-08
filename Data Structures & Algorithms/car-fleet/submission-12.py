class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(p, s) for p, s in zip(position, speed)]
        pairs.sort(key = lambda x: -x[0])  # pair.sort(reverse = True)
        stack = [] #
        for p, s in pairs:
            t = (target - p) / s
            if not stack or t > stack[-1]:
                # less time -> quicker, join car fleet
                stack.append(t)
        return len(stack)




        
