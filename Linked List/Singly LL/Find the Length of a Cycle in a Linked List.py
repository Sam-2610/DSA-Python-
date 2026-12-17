class Solution:
    def countLoopLength(self, meeting_point):
        length = 1
        current = meeting_point.next

        # Walk the loop until we return to the meeting node
        while current is not meeting_point:
            length += 1
            current = current.next

        return length

    def lengthOfLoop(self, head):
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            # Meeting point confirms a loop exists
            if slow is fast:
                return self.countLoopLength(slow)

        # Fast reached the end, so there is no loop
        return 0