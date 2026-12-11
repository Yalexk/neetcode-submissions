class MedianFinder:

    def __init__(self):
        self.lo = [] # maxHeap
        self.hi = [] # minHeap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo) + 1:
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.hi) > len(self.lo):
            return float(self.hi[0])
        
        return (self.hi[0] - self.lo[0]) / 2