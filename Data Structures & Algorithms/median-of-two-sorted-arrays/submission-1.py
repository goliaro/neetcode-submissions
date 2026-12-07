class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = (nums1, nums2) if len(nums1) <= len(nums2) else (nums2, nums1)
        left_numel = (len(A) + len(B)) // 2
        # binary search on number of elements taken from shorter array
        l=0; r=len(A)+1
        inf=1e7
        while l<r:
            a_numel = (l+r)//2 #number of elements to take from shorter array
            b_numel = left_numel - a_numel
            # need to compare right-most element in left chunks with left-most element in right chunks
            a_left = A[a_numel-1] if a_numel > 0 else -inf
            a_right = A[a_numel] if a_numel < len(A) else inf
            b_left = B[b_numel-1] if b_numel > 0 else -inf
            b_right = B[b_numel] if b_numel < len(B) else inf

            if a_left > b_right:
                # need to reduce elements from array a
                r = a_numel
            elif b_left > a_right:
                # need to reduce elements from array b (i.e. increase a)
                l = a_numel+1
            else:
                # we found the right partition!
                max_left = max(a_left, b_left)
                min_right = min(a_right, b_right)
                if (len(nums1)+len(nums2)) % 2 == 0:
                    # avg of max left and min right
                    return (max_left+min_right)/2
                else:
                    return min_right



