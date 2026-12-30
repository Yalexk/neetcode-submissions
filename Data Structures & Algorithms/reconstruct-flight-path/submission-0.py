class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        res = []
    
        graph = defaultdict(list)
        for u, v in tickets:
            graph[u].append(v)
            graph[u].sort(reverse=True)


        def dfs(node):
            while len(graph[node]) > 0:
                dfs(graph[node].pop())
            
            res.append(node)
        
        dfs("JFK")

        return res[::-1]
