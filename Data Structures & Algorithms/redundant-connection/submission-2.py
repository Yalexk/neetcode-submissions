class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # union find solution 
        # find n
        n = 0
        for u, v in edges:
            n = max(n, u, v)
        
        par = [i for i in range(n + 1)]
        cycle = set()
    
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

            if par1 < par2:
                # update all children of par2 to par1
                for i in range(len(par)):
                    if par[i] == par2:
                        par[i] = par1
            else:
                for i in range(len(par)):
                    if par[i] == par1:
                        par[i] = par2
            
            return False
        
        for u, v in edges:
            if union(u, v):
                return [u, v]
        
       