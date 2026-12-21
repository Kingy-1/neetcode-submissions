# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        i = 0
        curr = l1
        l1_val = []

        while curr:
            l1_val.append(curr.val*(10**i))
            i += 1
            curr = curr.next
        
        i = 0
        curr = l2
        l2_val = []

        while curr:
            l2_val.append(curr.val*(10**i))
            i += 1
            curr = curr.next
        
        total = str(sum(l1_val) + sum(l2_val))[::-1]
        print(l1_val, l2_val, total)

        head = ListNode(val=total[0])#, next=ListNode())
        
        
        for i in range(1, len(total)):
            if i == 1:
                curr = ListNode()
                head.next = curr
            curr.val = total[i]
            if i != len(total) - 1:
                curr.next = ListNode()
            curr = curr.next
        
        return head