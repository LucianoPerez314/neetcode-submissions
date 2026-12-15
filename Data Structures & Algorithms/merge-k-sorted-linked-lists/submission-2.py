# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # the approach is that we keep a pointer in each linked list starting at each head, 
        # we add the smallest value from the set of nodes pointed to by our pointers 
        # and shift the pointer of that selected node to point to its 
        # next item in that linked list.

        # edge case
        if len(lists) == 0:
            return None
        

        # put heads in frontier. 
        frontier = []
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(frontier, (head.val, i, head))

        # edge case where all heads are None
        if len(frontier) == 0:
            return None

        # initialize resulting head as first element popped.
        val, i, curr = heapq.heappop(frontier) 
        head = ListNode(val=val)
        prev = head # current node in the result list.

        # add next from the recently popped if not null. 
        if curr.next:
            heapq.heappush(frontier, (curr.next.val, i, curr.next))
        
        while len(frontier) > 0:
            val, i, curr = heapq.heappop(frontier)
            prev.next = ListNode(val)
            prev = prev.next

            if curr.next:
                heapq.heappush(frontier, (curr.next.val, i, curr.next))
            
        return head
        
        

