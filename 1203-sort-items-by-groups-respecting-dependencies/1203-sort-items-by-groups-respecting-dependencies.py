from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Assign a unique group ID to each ungrouped item (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
                
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
                    
        def topo_sort(graph: list[list[int]], indegree: list[int], total_nodes: int) -> list[int]:
            q = deque([i for i in range(total_nodes) if indegree[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == total_nodes else []
            
        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []
            
        group_order = topo_sort(group_graph, group_indegree, group_id)
        if not group_order:
            return []
            
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)
            
        ans = []
        for g in group_order:
            ans.extend(ordered_groups[g])
            
        return ans
