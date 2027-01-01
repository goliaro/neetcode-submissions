class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ## Recursion
        # if len(nums) == 0:
        #     return [[]]
        
        # perms = self.permute(nums[1:])
        # res = []
        # for p in perms:
        #     for i in range(len(p)+1):
        #         p_new = p[:i] + nums[0:1] + p[i:]
        #         res.append(p_new)
        # return res

        # ## Iterative approach
        # perms = [[]]

        # for num in nums:
        #     new_perms = []
        #     for perm in perms:
        #         for i in range(len(perm)+1):
        #             new_perms.append(
        #                 perm[:i] + [num] + perm[i:]
        #             )
        #     perms = new_perms
        # return perms


        ## Backtracking
        # pick item among those not selected yet, backtrack on length, undo and pick another number
        results = []
        picked=[False]*len(nums)
        current=[]
        def backtrack():
            if len(current) == len(nums):
                results.append(current[:])
                return
            
            for i in range(len(picked)):
                if picked[i]:
                    continue
                picked[i] = True
                current.append(nums[i])
                backtrack()
                current.pop()
                picked[i] = False
        backtrack()
        return results
            
