"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key = lambda x: x.start)
        heap = []

        for iv in intervals:
            if heap and heap[0] <= iv.start:
                heapq.heappop(heap)   # earliest room is free, take it over
            heapq.heappush(heap, iv.end)  # this room is now busy until iv.end

        return len(heap)

                

