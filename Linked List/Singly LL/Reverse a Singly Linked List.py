class ListNode:
    def __init__(self, val, next = None):
        self.val = val
        self.next = next

class Solution:
   def reverseList(self, head):
        prev = None
        current = head
        # Traverse nodes and reverse one link per step.
        while current is not None:
            front = current.next
            current.next = prev
            prev = current
            current = front
        return prev

