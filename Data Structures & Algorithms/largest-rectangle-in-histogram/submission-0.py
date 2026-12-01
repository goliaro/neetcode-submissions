class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # each bar can contribute min(min_left, min_right, height)

        # when does it not make sense to add a bar?
        # if height < min_left and (height-min_left*rectangle_length)< length until end or another bar on the right < height -> skip this bar, start new candidate

        # stack of bars to the left in 

        # treat each bar as limiting factor. Then, max_rectange(bar) = height*(distance to previous lower + distance to next lower)
        minleft=[-1]*len(heights)
        minright=[len(heights)]*len(heights)
        stack_left = []
        stack_right = []
        for index, height in enumerate(heights):
            # we are looking for previous smaller, so we need a strictly increasing stack
            # at each step, we pop anything >= current item, then set solution of current item to top of stack (if anything is left)
            while stack_left and heights[stack_left[-1]] >= height:
                stack_left.pop()
            if stack_left:
                minleft[index] = stack_left[-1]
            stack_left.append(index)

            # next smaller on the right: need a non-decreasing queue. We pop anything > current one,
            # (and set current to solution), then add
            while stack_right and heights[stack_right[-1]] > height:
                prev_idx = stack_right.pop()
                minright[prev_idx] = index
            stack_right.append(index)
        
        # print(minleft)
        # print(minright)
        max_area=0
        # areas=[]
        for index, height in enumerate(heights):
            # areas.append(height * (minright[index]-minleft[index]-1)) # exclusive
            area = height * (minright[index]-minleft[index]-1) # exclusive
            max_area = max(max_area, area)
        # print(areas)
        return max_area