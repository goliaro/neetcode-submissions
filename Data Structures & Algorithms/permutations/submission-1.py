class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]
        
        perms = self.permute(nums[1:])
        res = []
        for p in perms:
            for i in range(len(p)+1):
                # p_copy = p[:]
                # p_copy.insert(i, nums[0])
                p_new = p[:i] + nums[0:1] + p[i:]
                res.append(p_new)
        return res
