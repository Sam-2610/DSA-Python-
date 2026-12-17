class Solution:
    def removeDuplicates(self, head):
        current = head

        while current is not None and current.next is not None:
            if current.data == current.next.data:
                duplicate = current.next
                current.next = duplicate.next

                # Keep the backward link consistent
                if duplicate.next is not None:
                    duplicate.next.prev = current
            else:
                current = current.next

        return head