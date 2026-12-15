

class ListNode:
    def __init__(self, data, next = None):
        self.data = data
        self.next = next


   
def reverseList(self, head):
    previous = None
    current = head
        # Reverse links one by one.
    while current is not None:
        front = current.next
        current.next = previous
        previous = current
        current = front
    return previous

   
def isPalindrome(self, head):
    if head is None or head.next is None:
        return True
    slow = head
    fast = head
        # Move slow to middle node.
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    second_head = self.reverseList(slow.next)
    first = head
    second = second_head
        # Compare first half and reversed second half.
    while second is not None:
        if first.val != second.val:
            slow.next = self.reverseList(second_head)
            return False
        first = first.next
        second = second.next
    slow.next = self.reverseList(second_head)
    return True

#