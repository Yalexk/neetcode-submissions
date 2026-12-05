class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(node):
            seen.add(node)
            for nb in adj[node]:
                if nb not in seen:
                    dfs(nb)

        seen = set()
        res = 0
        for node in range(n):
            if node not in seen:
                res += 1
                dfs(node)

        return res

        
        
        
        