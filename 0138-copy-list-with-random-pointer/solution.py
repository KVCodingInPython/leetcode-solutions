"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if head is None:
            return head
        
        original_to_copy = {}
        cur_ptr = head

        while cur_ptr is not None:
            cur_node = cur_ptr
            new_node = Node(cur_ptr.val, cur_ptr.next, cur_ptr.random)

            original_to_copy[cur_ptr] = new_node

            cur_ptr = cur_ptr.next
        

        cur_ptr = head
        while cur_ptr is not None:
            copied_node = original_to_copy.get(cur_ptr)
            copied_node.random = original_to_copy.get(cur_ptr.random)
            copied_node.next = original_to_copy.get(cur_ptr.next)
            
            cur_ptr = cur_ptr.next



        return original_to_copy[head]
        
