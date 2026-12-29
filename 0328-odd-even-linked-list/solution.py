# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None or head.next.next is None:
            return head
        
        counter = 0
        cur_ptr = head
        parent_ptr = None
        tail_ptr = None

        while cur_ptr.next is not None:
            cur_ptr = cur_ptr.next
        
        tail_ptr = cur_ptr
        original_tail = tail_ptr
        cur_ptr = head.next
        parent_ptr = head
        while cur_ptr != original_tail:
            if counter % 2 == 0:
  
                next_ptr = cur_ptr.next
                parent_ptr.next = next_ptr
                tail_ptr.next = cur_ptr
                tail_ptr = cur_ptr
                tail_ptr.next = None

                cur_ptr = next_ptr
 
            else:
                parent_ptr = cur_ptr
                cur_ptr = cur_ptr.next
            
            counter += 1
            '''print(parent_ptr)
            print(cur_ptr)
            print(tail_ptr)'''
        
        if counter % 2 == 0:
            next_ptr = cur_ptr.next
            parent_ptr.next = next_ptr
            tail_ptr.next = cur_ptr
            tail_ptr = cur_ptr
            tail_ptr.next = None

            cur_ptr = next_ptr
        
        return head



                


            


        
