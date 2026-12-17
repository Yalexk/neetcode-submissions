class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])
        # greedy approach, take the one that ends earlier
        res = 0
        prev_end = None
        for s, e in intervals:
            if not prev_end:
                prev_end = e
                continue
            
            if s >= prev_end:
                prev_end = e
            else: # overlap
                res += 1
                prev_end = min(e, prev_end)

        
        return res

