class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        #sort the list nums first O(n+log(n))
        nums.sort()
        mainpt = 0
        while nums[mainpt] <= 0 and mainpt < len(nums) - 2:
            left = mainpt + 1
            #case when duplicate numbers found, move mianpt and move left
            if mainpt > 0 and nums[mainpt] == nums[mainpt - 1]:
                mainpt += 1
                continue
            right = len(nums) - 1
            target = 0 - nums[mainpt]
            while left < right:

                if target == (nums[left] + nums[right]): 
                    result.append([nums[mainpt], nums[left], nums[right]])
                    left = left + 1
                    right = right - 1
                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                addup = nums[left] + nums[right]
                if addup < target: 
                    left = left + 1
                if addup > target: 
                    right = right - 1
            mainpt = mainpt + 1
        return result
            

        
        