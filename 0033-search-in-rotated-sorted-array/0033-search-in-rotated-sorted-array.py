class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            # First check if left, right, or mid is the target
            if nums[left] == target:
                return left
            elif nums[right] == target:
                return right
            elif nums[mid] == target:
                return mid

            if nums[mid] > target:

                # Case 1: The rotation point is in the right half
                if nums[mid] > nums[right]:

                    # Target is within the sorted left half
                    if target >= nums[left]:
                        right = mid - 1
                        left += 1

                    # Otherwise, search the right half
                    else:
                        left = mid + 1
                        right -= 1

                # Case 2: The right half is sorted
                # Target is smaller than mid, so search the left half
                else:
                    right = mid - 1
                    left += 1

            else:  # nums[mid] < target

                # Case 3: The right half is sorted
                if nums[mid] <= nums[right]:

                    # Target is within the sorted right half
                    if target <= nums[right]:
                        left = mid + 1
                        right -= 1

                    # Target exceeds the maximum of the right half
                    else:
                        right = mid - 1
                        left += 1

                # Case 4: The left half is sorted
                # Target is greater than mid, so search the right half
                else:
                    left = mid + 1
                    right -= 1

        # Target does not exist in the array
        return -1