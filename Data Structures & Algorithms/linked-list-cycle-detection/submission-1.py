# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dict = {}
        current = head
        while current and current not in dict:
            if current not in dict:
                dict[current] = current.next
            current = current.next

        if current:
            return True
        else:
            return False           

