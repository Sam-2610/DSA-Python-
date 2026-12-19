class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head

        length = 1
        tail = head

        # Find the tail and the list length
        while tail.next is not None:
            tail = tail.next
            length += 1

        # Rotating by a full length changes nothing
        k = k % length
        if k == 0:
            return head

        # Form a temporary circle
        tail.next = head

        newTail = head
        for _ in range(length - k - 1):
            newTail = newTail.next

        newHead = newTail.next

        # Break the circle at the new tail
        newTail.next = None

        return newHead