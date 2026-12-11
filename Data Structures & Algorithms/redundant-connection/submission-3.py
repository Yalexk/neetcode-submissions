class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        par = [i for i in range(n + 1)]
        rank = [1] * (n + 1)
    
        def find(node):
            # return the parent of a node (connected, lower)
            par[node] = par[par[node]] # small optimisation
            cur, parent = node, par[node]
            while cur != parent:
                cur = par[cur]
                parent = par[parent]
            
            return parent
        
        def union(n1, n2):
            par1, par2 = find(n1), find(n2)
            if par1 == par2:
                return True

            if rank[par1] < rank[par2]:
                par[par1] = par2
                rank[par2] += rank[par1]
            else:
                par[par2] = par1
                rank[par1] += rank[par2]

                
            
            return False
        
        for u, v in edges:
            if union(u, v):
                return [u, v]
        
       