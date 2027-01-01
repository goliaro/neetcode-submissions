class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        cur=[]; cur_sum=0

        nums = sorted(nums)

        def backtrack(i):
            nonlocal cur_sum
            if cur_sum==target:
                res.append(cur[:])
                return
            # if i >= len(nums) or cur_sum > target:
            #     return
            for j in range(i, len(nums)):
                if cur_sum + nums[j] > target:
                    return
                
                cur.append(nums[j])
                cur_sum += nums[j]
                backtrack(j)
                cur.pop()
                cur_sum -= nums[j]
            # backtrack(i+1)
        
        backtrack(0)
        return res