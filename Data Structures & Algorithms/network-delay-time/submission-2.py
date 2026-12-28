class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # priority bfs - add nodes to a queue and we always traverse the shortest path

        # construt the graph
        graph = [[] for _ in range(n + 1)]
        for u, v, t in times:
            graph[u].append((v, t))
        
        visited = set()
        min_path = 0
        q = []

        heapq.heappush(q, (0, k))
        while q:
            path, node = heapq.heappop(q)

            if node in visited:
                continue

            visited.add(node)
            min_path = path

            for nb, time in graph[node]:
                if nb not in visited:
                    heapq.heappush(q, (path + time, nb))
        
        if len(visited) < n:
            return -1

        return min_path



