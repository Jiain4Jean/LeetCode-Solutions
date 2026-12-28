# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #use fast and slow pointer appraoch to find mid of LList,
        fast = head
        slow = head
        while fast.next != None and fast.next.next != None:
            fast = fast.next.next
            slow = slow.next
        #then at the end of the loop, fast is tail of 2ndFalf, 
        #slow is end of 1stHalf, slow.next head of 2nd Half
        l1 = head
        l2 = slow.next
        slow.next = None #cut off connection of l1 and l2

        #reverse the 2nd half
        parent = None
        current = l2
        while current != None: 
            child = current.next #save the child
            current.next = parent #reverse arrow 
            parent = current #new parent
            current = child #new current
        l2 = parent #reset the head of l2 after reverse, child can be none, but parent = current connot be none

        #merge l1 and l2
        while l2 != None:
            next1 = l1.next #save rest l1
            next2 = l2.next #save rest l2

            l1.next = l2 #append current_l2 into l1
            l2.next = next1 #connect rest of l1 to current_l2 .next

            l1 = next1 #move current_l1 forward
            l2 = next2 #move current_l2 forward
            

        
        