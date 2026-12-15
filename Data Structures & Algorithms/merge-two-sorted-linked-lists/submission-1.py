# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        c = None
        l = list1
        r = list2

        if l is None or r is None:
            return l if r is None else r
        
        if l.val < r.val:
            start = l
            c = l
        else:
            start = r
            c = r
        
        while l and r:
            if c == l:
                # can go to l.next or r.val
                if l.next and l.next.val < r.val:
                    l = l.next
                    c = l
                else:
                    t = l.next
                    l.next = r
                    l = t
                    c = r
            else:
                if r.next and r.next.val < l.val:
                    r = r.next
                    c = r
                else:
                    t = r.next
                    r.next = l
                    r = t
                    c = l
        return start