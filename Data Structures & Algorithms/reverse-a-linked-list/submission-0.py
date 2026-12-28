# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev_node = None 
        curr_pointer = head

        while (curr_pointer != None):
            next_node = curr_pointer.next

            curr_pointer.next = prev_node
            prev_node = curr_pointer
            curr_pointer = next_node

        return prev_node