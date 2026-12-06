class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # next_int={}
        # use nums[i] to mark whether i is present, then return first index
        # for each num, if num>len(nums) or num<0 -> do nothing
        # else nums[num] = "found"
        # old nums[num] -> process that
        # then do another pass, and return first integer

        # relaxing O(1) space
        found = [False]*(len(nums)+1) # [1,len+1]
        for num in nums:
            if num > 0 and num<= len(nums):
                found[num-1]=True
        for i in range(len(found)):
            if found[i] == False:
                return i+1