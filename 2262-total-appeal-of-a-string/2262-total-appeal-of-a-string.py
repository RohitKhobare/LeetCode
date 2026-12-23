class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        cur = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            ans += cur
        return ans
