class Solution:
    def findMin(self, nums: List[int]) -> int:
        #use binary search to find which segment contains the minimum
        left = 0
        right = len(nums) - 1
        while left <= right: 
            mid = left + (right - left) // 2
            if nums[mid - 1] > nums[mid] and mid != 0: #check if mid pointing at the min, by default: any number's left should be smaller than that number, except min
                return nums[mid]

            if nums[mid] >= nums[left]:
                if nums[right] < nums[mid]: #means the right-segment contains min
                    left = mid + 1
                else: # nums in right > mid > left implies left is the min
                    return nums[left]
            else: #nums[left] greater than nums[mid] means left segment contains min
                right = mid - 1

                
        