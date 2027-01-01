class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        a=-1
        b=len(intervals)

        for i, (start,end) in enumerate(intervals):
            if end < newInterval[0]:
                a = i
            if start > newInterval[1]:
                b = i
                break
        if b == a+1:
            new_interval = newInterval
        else:
            new_interval = [
                min(newInterval[0], intervals[a+1][0]),
                max(newInterval[1], intervals[b-1][1])
            ]
        # print(intervals[:a+1])
        # print(new_interval)
        # print(intervals[b:])
        # print(a,b)
        return intervals[:a+1] + [new_interval] + intervals[b:]