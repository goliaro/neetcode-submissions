class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result=[0]*len(temperatures)
        stack = []

        # want to find the next greater -> stack of non-increasing entries
        for index, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prev_idx = stack.pop()
                result[prev_idx] = index - prev_idx
            
            stack.append(index)
        return result
            