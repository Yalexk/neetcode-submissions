class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        res = []

        for x, y in points:
            distance = math.sqrt((0 - x)**2 + (0 - y)**2)
            distances.append((distance, x, y))
        
        heapq.heapify(distances)
        
        for _ in range(k):
            distance, x, y = heapq.heappop(distances)
            res.append([x, y])

        return res

        
