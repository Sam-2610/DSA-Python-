class ListNode:
   def __init__(self, value):
        self.data = value
        self.next = None


    
def findMiddle(self, head):
    # Move fast pointer two steps and slow pointer one step
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.data



