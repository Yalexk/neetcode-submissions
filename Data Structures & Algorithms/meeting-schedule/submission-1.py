"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if intervals == []:
            return True
            
        # intervals is a object
        intervals.sort(key = lambda x: x.start)

        end = intervals[0].end
        for interval in intervals[1:]:
            if interval.start < end:
                return False
            
            end = max(interval.end, end)
        
        return True
