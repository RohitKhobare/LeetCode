class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if not (mask >> i & 1) and (mask & need[i]) == need[i]:
                    new_mask = mask | (1 << i)
                    val = cur + score[i] * pos
                    if val > dp[new_mask]:
                        dp[new_mask] = val

        return dp[-1]
