class Solution:
    def delete_all_occur_of_x(self, head, key):
        current = head

        while current is not None:
            # Save next before unlinking the current node
            next_node = current.next

            if current.data == key:
                # Move head forward if the first node is deleted
                if current is head:
                    head = current.next

                if current.prev is not None:
                    current.prev.next = current.next

                if current.next is not None:
                    current.next.prev = current.prev

            current = next_node

        return head