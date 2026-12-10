class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj = [[] for _ in range(n + 1)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        start = None
        cycle = set()

        def dfs(start, prev, node):
            if start is None:
                if node in visited:
                    start = node
                    visited.clear()
                    dfs(start, prev, node)
                else:
                    visited.add(node)
                    for nb in adj[node]:
                        if nb != prev:
                            dfs(start, node, nb)
                    
            else:
                if node == start and start in visited:
                    return True
                
                visited.add(node)

                for nb in adj[node]:
                    if nb != prev:
                        if dfs(start, node, nb): 
                            cycle.add(node)
                            return True
                
                return False
                

        dfs(None, 0, 1)

        res = None
        for u, v in edges:
            if u in cycle and v in cycle:
                res = [u, v]
        
        return res


            



        

