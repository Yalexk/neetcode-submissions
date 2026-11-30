class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) >= 2:
            h1 = heapq.heappop(maxHeap)
            h2 = heapq.heappop(maxHeap)

            heapq.heappush(maxHeap, h1 - h2)
        
        if not maxHeap:
            return 0
        
        return -heapq.heappop(maxHeap)