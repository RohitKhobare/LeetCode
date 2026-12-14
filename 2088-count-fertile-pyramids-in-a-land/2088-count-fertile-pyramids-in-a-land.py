class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]
            ans = 0
            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])
                        ans += dp[i][j] - 1
            return ans

        return count(grid) + count(grid[::-1])
