class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []
        cur = None
        for interval in intervals:
            if cur is None: 
                cur = interval
                continue
            
            # if cur and interval overlap
            if interval[0] <= cur[1]:
                cur[1] = max(interval[1], cur[1])
            else:
                res.append(cur)
                cur = interval
        
        res.append(cur)
        return res 
