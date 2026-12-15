# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        frontier = []

        for i, head in enumerate(lists):
            if head:
                heapq.heappush(frontier, (head.val, i, head))
        if len(frontier) == 0:
            return None

        val, i, curr = heapq.heappop(frontier) 
        head = ListNode(val=val)
        prev = head

        if curr.next:
            heapq.heappush(frontier, (curr.next.val, i, curr.next))
        
        while len(frontier) > 0:
            val, i, curr = heapq.heappop(frontier)
            prev.next = ListNode(val)
            prev = prev.next

            if curr.next:
                heapq.heappush(frontier, (curr.next.val, i, curr.next))
            
        return head
        
        

