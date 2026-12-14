def deleteMiddle(self, head):
        # A list with 0 or 1 nodes has nothing left after deleting the middle
    if head is None or head.next is None:
        return None

    slow = head
    fast = head
    previous = None

    while fast is not None and fast.next is not None:
        previous = slow
        slow = slow.next
        fast = fast.next.next

    # Bypass the middle node tracked by slow
    assert previous is not None
    previous.next = slow.next
    return head