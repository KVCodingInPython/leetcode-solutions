
class Solution(object):
    def countPyramids(self, grid):
        rows = len(grid)
        cols = len(grid[0])

        dp = [[0] * cols for _ in range(rows)] # 2D table where (i,j) cell has val 'height'
        count = 0

        # Ordinary pyramids: bottom to top
        for i in range(rows - 1, -1, -1):
            for j in range(cols):
                if grid[i][j] == 1:

                    if i == rows - 1 or j == 0 or j == cols - 1:
                        dp[i][j] = 1

                    else:
                        dp[i][j] = min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        ) + 1

                    count += dp[i][j] - 1

        # Inverse pyramids: top to bottom
        dp = [[0] * cols for _ in range(rows)]

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:

                    if i == 0 or j == 0 or j == cols - 1:
                        dp[i][j] = 1

                    else:
                        dp[i][j] = min(
                            dp[i - 1][j - 1],
                            dp[i - 1][j],
                            dp[i - 1][j + 1]
                        ) + 1

                    count += dp[i][j] - 1

        return count


