"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: (x.start, x.end))
        min_heap = []

        for interval in intervals:
            start_t, end_t = interval.start, interval.end
            if not min_heap:
                heapq.heappush(min_heap, end_t)
            else:
                if min_heap[0] <= start_t:
                    heapq.heappop(min_heap)
                
                heapq.heappush(min_heap, end_t)
        
        return len(min_heap)