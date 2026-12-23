class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #using technique of monotonic decreasing deque, large->q(0) small->q(-1)
        #we store index of nums instead of number inside the queue
        #ensure queue are decreasing order, so every pop first is smallest in currentQ 
        result = []
        queue = collections.deque()
        left, right = 0, 0
        while right < len(nums):
            #pop every value in queue that less than nums[right], q[-1]->samllest in q
            while queue and nums[queue[-1]] < nums[right]:
                queue.pop()
            queue.append(right)

            #q store index, check if biggest value's index is out of bound of window
            if left > queue[0]: 
                queue.popleft()
            
            #when we move to next indes, store the biggest value from q into res
            if (right + 1) >= k:
                result.append(nums[queue[0]]) #q(0) store indes of biggest value in q
                left = left + 1 
            
            right = right + 1
        return result