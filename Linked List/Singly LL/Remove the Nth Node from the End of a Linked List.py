class Node:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
 
class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = Node(0, head)
        fast = dummy
        slow = dummy
        
        # Create n-node gap between fast and slow.
        for _ in range(n):
            fast = fast.next
        
        # Move until fast reaches last node.
        while fast.next is not None:
            fast = fast.next
            slow = slow.next
        
        # Bypass deletion target.
        slow.next = slow.next.next
        return dummy.next
 
