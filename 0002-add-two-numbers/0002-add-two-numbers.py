# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode(0) #a fake header, just to initialize the LinkedList
        pt = head
        carry = 0
        while l1 != None or l2 != None:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            total = str(val1 + val2 + carry)
            if len(total) > 1:
                digit = int(total[1])
                carry = int(total[0])
            else:
                digit = int(total[0])
                carry = 0
            #link the nodes together
            Node = ListNode(digit)
            pt.next = Node
            #increment
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            pt = pt.next

        #after we run thru both lists, if there are still extra digit / carrier carry 1 more #
        if carry != 0:
            Node = ListNode(carry)
            pt.next = Node
        #return node
        return head.next


        