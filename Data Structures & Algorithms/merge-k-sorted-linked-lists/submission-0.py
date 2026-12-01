# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # add tuple with (item, node) for each list head to heap
        # while heap is not empty, pop item, and if the corresponding node has a next, then push that onto the heap
        heap = []
        index=0
        for head in lists:
            if head:
                heapq.heappush(heap, (head.val, index, head))
                index+=1
        result_head, result_tail = None, None
        while heap:
            _, _, next_node = heapq.heappop(heap)
            if result_head is None:
                assert result_tail == None
                result_head = next_node
                result_tail = next_node
            else:
                assert result_tail is not None
                result_tail.next = next_node
                result_tail = next_node
            if next_node.next is not None:
                heapq.heappush(heap, (next_node.next.val, index, next_node.next))
                index+=1
            next_node.next = None
        return result_head
            