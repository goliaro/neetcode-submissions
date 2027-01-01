class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        cur=[]; cur_sum=0

        def backtrack(i):
            nonlocal cur_sum
            if cur_sum==target:
                res.append(cur[:])
                return
            if i >= len(nums) or cur_sum > target:
                return
            
            cur.append(nums[i])
            cur_sum += nums[i]
            backtrack(i)
            cur.pop()
            cur_sum -= nums[i]
            backtrack(i+1)
        
        backtrack(0)
        return res