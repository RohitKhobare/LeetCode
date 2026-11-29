class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
            
        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            if root_u == root_v:
                ans.append(True)
                continue
                
            valid = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    valid = False
                    break
                    
            if valid:
                parent[root_u] = root_v
                ans.append(True)
            else:
                ans.append(False)
                
        return ans
