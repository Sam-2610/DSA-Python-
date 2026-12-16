class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head

        # If fast reaches the end, there is no cycle
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            # Both pointers meet only inside a cycle
            if slow is fast:
                return True

        return False