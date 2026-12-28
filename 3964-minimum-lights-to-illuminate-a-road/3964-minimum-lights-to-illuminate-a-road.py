class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        curr = 0
        unlit = 0
        ans = 0
        for i in range(n):
            curr += diff[i]
            if curr == 0:
                unlit += 1
            else:
                ans += (unlit + 2) // 3
                unlit = 0

        ans += (unlit + 2) // 3
        return ans
