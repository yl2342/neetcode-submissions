class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # keep a stack of bars in increasing height order,
        # each stored with the earliest index where that height can start.
        # When we see a new bar that is shorter than the top of the stack,
        # it means the taller bar on top can’t extend further to the right.
        # So we pop it and compute the area it could cover.
        # The new shorter bar can start from as far left as the popped bar’s start index, so we reuse that index.
        # After the pass, we compute areas for any bars still in the stack, extending them to the end.
        n = len(heights)
        max_area = 0
        stack = [] # (start_index, height)
        for i, h in enumerate(heights):
            start_index = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                max_area = max(max_area, height * (i - index))
                start_index = index
            stack.append((start_index, h))
        for i, h in stack:
            max_area = max(max_area, (n - i) * h)
        return max_area
            
            



        