class Solution:
    def reverseKGroup(self, head, k):
        if head is None or k <= 1:
            return head

        # If fewer than k nodes remain, leave them as they are
        temp = head
        for _ in range(k):
            if temp is None:
                return head
            temp = temp.next

        previous = None
        current = head

        for _ in range(k):
            front = current.next
            current.next = previous
            previous = current
            current = front

        # head is now the tail of the reversed group, so link it to the rest
        head.next = self.reverseKGroup(current, k)

        return previous