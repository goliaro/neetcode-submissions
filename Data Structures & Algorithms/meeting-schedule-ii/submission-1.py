"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        events = {}
        for interval in intervals:
            events[interval.start] = events.get(interval.start,0) + 1
            events[interval.end] = events.get(interval.end,0) - 1
        
        num_events=0
        max_events=0
        for event in sorted(events):
            num_events += events[event]
            max_events = max(max_events, num_events)
        return max_events