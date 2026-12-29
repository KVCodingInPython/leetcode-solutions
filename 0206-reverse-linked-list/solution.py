# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        parentPtr = None
        cur_ptr = head
        while cur_ptr is not None:
            nextPtr = cur_ptr.next
            cur_ptr.next = parentPtr
            parentPtr = cur_ptr
            cur_ptr = nextPtr

        return parentPtr
            

      
            




        
