class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def check_possible_sum(target_sum):
            subarray_sum=0
            num_subarrays=1
            for num in nums:
                if subarray_sum+num <= target_sum:
                    # add current number to current subarray
                    subarray_sum+=num
                else:
                    if num_subarrays == k:
                        return False
                    num_subarrays += 1
                    subarray_sum = num
            return True
        
        l, r = max(nums), sum(nums)
        best_res=r
        while l<r:
            mid = (r+l) // 2
            if not check_possible_sum(mid):
                l=mid+1
            else:
                best_res=mid
                r=mid
        return best_res
            