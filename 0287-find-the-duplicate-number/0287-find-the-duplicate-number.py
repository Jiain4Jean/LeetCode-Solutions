class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #view the array as a linkedList, since len = n and range = 1-n, 
        # we can read value: j in index_i as node_i point to node_j
        #solution base on a thm: Floyd's cycle detection st slow and fast pointer detect cycle
        #the node with repeated num will have 2 nodes point to it, it is the beginning of cycle
        #the distance from start_node to the repeated_node is same as distance from slow/fast pointer intersection to repeated_node

        slow, fast = 0, 0 #node zero will never be the start of cycle 
        while True:
            slow = nums[slow] #move next node
            fast = nums[nums[fast]] #move to next.next node
            if slow == fast: #find the index of slow/fast intersection 
                break
        
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow #return the numbers that repeated 
