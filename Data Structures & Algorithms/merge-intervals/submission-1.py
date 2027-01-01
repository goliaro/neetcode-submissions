class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        events={}
        for start,end in intervals:
            events[start] = events.get(start,0) + 1
            events[end] = events.get(end,0) - 1
        
        cur_events=0
        result=[]
        new_event=[]
        for event in sorted(events):
            if cur_events == 0:
                new_event.append(event)
            cur_events += events[event]
            if cur_events == 0:
                new_event.append(event)
                result.append(new_event[:])
                new_event = []
        return result