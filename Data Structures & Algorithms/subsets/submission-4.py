class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # initialize subsets to be empty
        # iterate over the number, and add each number to the existing subsets
        # result=[[]]
        # for num in nums:
        #     result += [subset+[num] for subset in result]
        # return result


        # # binary way
        # n = len(nums)
        # res=[]
        # for i in range(2**n):
        #     # is a number, we insert item j in the subset if bit j is set to 1
        #     res.append([nums[j]  for j in range(n) if i & (1<<j)])
        # return res


        res=[]
        current=[]

        def backtrack(pos):
            # termination
            if pos >= len(nums):
                res.append(current.copy())
                return
            # make move
            current.append(nums[pos])
            # explore further
            backtrack(pos+1)
            # undo move
            current.pop()
            # explore further
            backtrack(pos+1)
        
        backtrack(0)
        return res