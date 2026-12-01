class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
        Def know how to do this, simple binary search
        Formula: m= (l+r)//2 or m= l + (r-l)//2 
        
        Need while loop, check if m = target, m < target, m > target
        '''

        l, r = 0, len(nums)-1

        while l<=r:
            m = (l + r) // 2

            if nums[m] < target: 
                l = m + 1

            elif nums[m] > target: 
                r = m - 1

            else: return m
        
        return -1


