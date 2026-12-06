class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # # relaxing O(1) space
        # found = [False]*(len(nums)+1) # [1,len+1]
        # for num in nums:
        #     if num > 0 and num<= len(nums):
        #         found[num-1]=True
        # for i in range(len(found)):
        #     if found[i] == False:
        #         return i+1
        
        # solution with O(1) space
        # negative marking (so we can avoid cycling, because marking one entry doesn't remove its contents)

        # but we need to first remove negative entries (which don't matter anyways)
        for i,num in enumerate(nums):
            if num <= 0:
                nums[i] = len(nums)+2
        
        for i,num in enumerate(nums):
            if abs(num) <= len(nums):
                nums[abs(num)-1] = -abs(nums[abs(num)-1])
        
        for i, num in enumerate(nums):
            if num > 0:
                return i+1
        return len(nums)+1
        