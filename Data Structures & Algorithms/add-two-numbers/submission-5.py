# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        i = 0
        total = 0

        while l1 or l2:
            if l1 and l2:
                total += l1.val*10**i + l2.val*10**i
                l1 = l1.next
                l2 = l2.next
            elif l1:
                total += l1.val*10**i
                l1 = l1.next
            elif l2:
                total += l2.val*10**i
                l2 = l2.next
            i += 1
        
        total = str(total)#[::-1]
        
        if not total:
            return ListNode()
        
        head = ListNode(int(total[len(total)-1]))

        if len(total) > 1:
            head.next = ListNode()
            curr = head.next

        for i in range(len(total)-2, -1, -1):
            curr.val = int(total[i])
            if i != 0:
                curr.next = ListNode()
                curr = curr.next
        
        return head
