# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #try not using hashmap to solve this problem: 
        #fast pointer and slow pointer st fast move 2 nodes, slow move 1
        #if fast reach Null/end return False
        #if fast meet with slow return True
        fast = head
        slow = head
        while fast != None and fast.next != None:
            fast = fast.next.next
            slow = slow.next
            if fast == slow:
                return True
        
        return False
        