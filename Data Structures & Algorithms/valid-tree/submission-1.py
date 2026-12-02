class Node:
    def __init__(self, value):
        self.val = value
        self.neighbours = []

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        nodeMap = {}
        for i in range(n):
            nodeMap[i] = Node(i)
        
        for u, v in edges:
            nodeMap[u].neighbours.append(nodeMap[v])
            nodeMap[v].neighbours.append(nodeMap[u])
        
        visited = set()
        visiting = set()

        def dfs(prev, node): # return True if cycle detected
            if node in visited: return False
            if node in visiting: return True

            visiting.add(node)

            for nb in node.neighbours:
                if nb != prev:
                    if dfs(node, nb): return True
            
            visiting.remove(node)
            visited.add(node)
            
            return False
    
        for i in range(n):
            if dfs(None, nodeMap[i]): return False

        if len(edges) == n - 1:
            return True
        
        return False