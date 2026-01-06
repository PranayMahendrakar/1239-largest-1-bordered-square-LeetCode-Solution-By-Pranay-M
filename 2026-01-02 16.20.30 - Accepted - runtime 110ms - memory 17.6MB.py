class Solution:
    def largest1BorderedSquare(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        
        # Precompute consecutive 1s going left and up from each cell
        left = [[0] * n for _ in range(m)]
        up = [[0] * n for _ in range(m)]
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    left[i][j] = left[i][j-1] + 1 if j > 0 else 1
                    up[i][j] = up[i-1][j] + 1 if i > 0 else 1
        
        # Find largest square
        max_side = 0
        
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                # Maximum possible side from this cell as bottom-right corner
                side = min(left[i][j], up[i][j])
                
                while side > max_side:
                    # Check if top-right and bottom-left corners have enough 1s
                    top_right = i - side + 1
                    bottom_left = j - side + 1
                    
                    if left[top_right][j] >= side and up[i][bottom_left] >= side:
                        max_side = side
                        break
                    side -= 1
        
        return max_side * max_side