class MedianFinder:

    def __init__(self):
        self.minHeap = []
        heapq.heapify(self.minHeap)

        self.maxHeap = []
        heapq.heapify(self.maxHeap)

        self.n = 0
    def addNum(self, num: int) -> None:
        self.n += 1
        if self.n == 1:
            heapq.heappush(self.minHeap, num)
        elif self.n == 2:
            right = heapq.heappop(self.minHeap)
            heapq.heappush(self.minHeap, max(num, right))
            heapq.heappush(self.maxHeap, -min(num, right))
        else:
            left = -heapq.heappop(self.maxHeap)
            right = heapq.heappop(self.minHeap)
            
            heapq.heappush(self.minHeap, max(left, right, num))
            heapq.heappush(self.maxHeap, -min(left, right, num))
            
            mid = sorted([left, right, num])[1]
            if len(self.maxHeap) < len(self.minHeap):
                heapq.heappush(self.maxHeap, -mid)
            else:
                heapq.heappush(self.minHeap, mid)

    def findMedian(self) -> float:
        if self.n % 2 == 0:
            return (self.minHeap[0] - self.maxHeap[0]) / 2
        else:
            return float(self.minHeap[0])