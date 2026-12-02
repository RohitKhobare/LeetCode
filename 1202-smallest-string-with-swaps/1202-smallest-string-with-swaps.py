from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
            
        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        res = list(s)
        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch
                
        return "".join(res)
