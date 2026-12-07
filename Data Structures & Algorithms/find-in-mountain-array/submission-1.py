class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        # find i first
        array_len = mountainArr.length()
        l=1; r=array_len-1
        # i = (l+r)//2
        while l<r:
            i = (l+r) // 2
            # print(f"l={l}, r={r}, i={i}")
            left, middle, right = mountainArr.get(i-1), mountainArr.get(i), mountainArr.get(i+1)
            if left>middle:
                r=i
            elif right > middle:
                l=i+1
            else:
                break
        
        min_left, min_right = mountainArr.get(0), mountainArr.get(array_len-1)
        if target > middle or target<min(min_left, min_right):
            return -1
        
        # binary search item on the two halves, left one first
        if target >= min_left:
            l=0; r=i+1
            while l<r:
                mid = (l+r) // 2
                mid_el = mountainArr.get(mid)
                if mid_el == target:
                    return mid
                elif mid_el < target:
                    l=mid+1
                else:
                    r=mid
        
        # try right
        l=i+1; r=array_len
        while l<r:
            mid = (l+r) // 2
            mid_el = mountainArr.get(mid)
            if mid_el == target:
                return mid
            elif mid_el < target:
                r=mid
            else:
                l=mid+1
        
        return -1
