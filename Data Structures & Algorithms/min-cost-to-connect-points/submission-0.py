class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        # create a heap containing every combination of edges (n^2logn)
        heap = []

        for i in range(n):
            for j in range(i + 1, n):
                xi, yi = points[i][0], points[i][1]
                xj, yj = points[j][0], points[j][1]

                dist = abs(xi - xj) + abs(yi - yj)
                heap.append((dist, i, j))
       
        heapq.heapify(heap)

        # union find algorithm to detect cyles 
        parent = [i for i in range(n)]
        rank = [1] * n
        def find(i):
            p = parent[i]
            cur = i
            while cur != p:
                parent[cur] = parent[parent[cur]] # compression
                cur = p
                p = parent[cur]

            return p
        
        # union - return True if they don't a parent
        def union(i, j):
            pi, pj = find(i), find(j)
            if pi == pj:
                return False
            
            # higher rank takes priority
            if rank[pi] > rank[pj]:
                parent[pj] = pi
                rank[pi] += rank[pj]
            else:
                parent[pi] = pj
                rank[pj] += rank[pi]

            return True

        res = 0
        edges = n - 1
        while heap:
            dist, i, j = heapq.heappop(heap)
            if union(i, j):
                res += dist
                edges -= 1
                if edges == 0:
                    return res
                
        
        return res
            


            

