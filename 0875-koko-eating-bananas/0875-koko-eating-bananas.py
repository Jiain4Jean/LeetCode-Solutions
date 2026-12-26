class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #upperbound of the rate k is maximum num of banana in piles
        #since piles only contains positive values, lower bound to start with is k = 1
        #use binary search procedure to find k between 1 to max(piles)
        left = 1
        right = max(piles)
        result = right #start with max, keep updating result untile we found feasible min
        
        while left <= right:
            mid = (left + right) // 2
            #use for loop to stimulate process of Koko eat banana
            #find out if mid is feasible solution 
            hours = 0
            for p in piles:
                hours = hours + math.ceil(p / mid)
            
            if hours <= h:
                result = mid
                right = mid - 1
            else:
                left = mid + 1

        return result