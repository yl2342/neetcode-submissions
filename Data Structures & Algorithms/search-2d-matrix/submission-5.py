class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # flatten 2D to 1D
        ROWS, COLS = len(matrix), len(matrix[0])
        l, r = 0, ROWS * COLS -1
        while l <= r:
            m = l + (r - l) // 2
            row_idx, col_idx = m // COLS, m % COLS
            if target < matrix[row_idx][col_idx]:
                r = m - 1
            elif target > matrix[row_idx][col_idx]:
                l = m + 1
            else:
                return True
        return False


        
        


        