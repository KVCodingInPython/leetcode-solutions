# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if self is None:
            return []
        
        nums = {}
        ptr = head
        parentPtr = None
        while ptr is not None:
            if ptr.val not in nums:
                nums[ptr.val] = 1
                parentPtr = ptr
            
            else:
                parentPtr.next = ptr.next

            ptr = ptr.next
       

        return head



        
