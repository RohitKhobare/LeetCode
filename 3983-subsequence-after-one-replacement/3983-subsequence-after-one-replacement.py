class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
            
        prefix = [m + 1] * (n + 1)
        prefix[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                j += 1
                prefix[i + 1] = j
            else:
                break
                
        if prefix[n] <= m:
            return True
            
        suffix = [-1] * (n + 1)
        suffix[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suffix[i] = j
                j -= 1
            else:
                break
                
        for i in range(n):
            if prefix[i] < suffix[i + 1]:
                return True
                
        return False
