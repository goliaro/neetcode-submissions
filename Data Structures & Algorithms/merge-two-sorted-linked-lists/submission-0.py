# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        head=ListNode()
        cur=head
        h1, h2 = list1, list2
        while True:
            if h1 is not None and h2 is not None:
                if h1.val <= h2.val:
                    cur.next = h1
                    h1 = h1.next
                    cur = cur.next
                else:
                    cur.next = h2
                    h2 = h2.next
                    cur = cur.next
            elif h1 is not None:
                cur.next = h1
                h1 = h1.next
                cur = cur.next
            elif h2 is not None:
                cur.next = h2
                h2 = h2.next
                cur = cur.next
            else:
                break
        return head.next