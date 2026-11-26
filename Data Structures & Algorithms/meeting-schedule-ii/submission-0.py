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

        for room in intervals:
            start_time, end_time = room.start, room.end
            if not min_heap:
                heapq.heappush(min_heap, (end_time, start_time))
            else:
                if start_time < min_heap[0][0]:
                    heapq.heappush(min_heap, (end_time, start_time))
                else:
                    _, temp_start_time = heapq.heappop(min_heap)
                    heapq.heappush(min_heap, (end_time, temp_start_time))
        
        return len(min_heap)