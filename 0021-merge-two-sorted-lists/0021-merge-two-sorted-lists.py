# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #let list1 and list2 be A and B --> more readable code
        #list B always the longer one
        A, B = list1, list2
        #check if any list are given as empty
        if A == None: 
            return B
        if B == None:
            return A
        #define head, start with smallest head value 
        if A.val < B.val:
            head = A
            A = A.next
        else:
            head = B
            B = B.next

        #pointers to keep track the tail of merged List
        pt = head
        while A != None and B != None:
            if A.val < B.val:
                pt.next = A
                A = A.next
            else: 
                pt.next = B
                B = B.next
            pt = pt.next
        
        if A == None: 
            pt.next = B
        if B == None:
            pt.next = A
    
        return head
                
            
        