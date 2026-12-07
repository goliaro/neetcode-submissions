# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # 1 -> 2 -> 3 -> 4 -> 5 -> 6
        # 1 -> 2 -> 3   4 -> 5 -> 6
        # dummy -> 1 -> 2 -> 3
        # dummy -> 3 -> 2 -> 1 -> next head (or none)

        # initial for loop: check if there are k elements. 
        # if not, nothing to do, if there are, save next_head
        # 1 <- 2 <- 3
        # swap, set initial prev to next head, then at the end set dummy's next to last one

        # at end of function:
        # dummy -> 3 -> 2 -> 1 -> 4 ...
        # next call: 1(dummy) -> 4 -> 5 -> 6
        # next_head = None
        # 4->next head, 6->dummy

        def reverse_group(dummy):
            # print("dummy:", dummy.val)
            # prev is the dummy for the first group, or last node from previous group for later ones
            next_head = dummy.next
            for i in range(k):
                if not next_head:
                    # # not enough nodes to form a group, return
                    # print(f"i={i}, returning None")
                    return None
                next_head = next_head.next
            
            prev,cur = dummy,dummy.next
            while cur != next_head:
                nxt = cur.next
                cur.next=prev
                prev,cur = cur,nxt
            old_first = dummy.next
            dummy.next = prev # first item should point to formerly last
            # old first item (now last)
            old_first.next = next_head
            return old_first

        d = ListNode(0,head)
        ptr = d
        while ptr:
            ptr = reverse_group(ptr)

        return d.next

            
                
            
            