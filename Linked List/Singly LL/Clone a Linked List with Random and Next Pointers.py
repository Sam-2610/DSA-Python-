class Node:
    def __init__(self, val, next = None, random = None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head):
        if head is None:
            return None

        current = head

        # Insert a clone right after each original node
        while current is not None:
            cloned_node = Node(current.val)
            cloned_node.next = current.next
            current.next = cloned_node
            current = cloned_node.next

        current = head

        # A clone's random is the clone of the original's random, which sits right after it
        while current is not None:
            if current.random is not None and current.next is not None:
                current.next.random = current.random.next
            cloned_node = current.next
            current = cloned_node.next if cloned_node is not None else None

        current = head
        cloned_head = head.next

        # Separate the interleaved list into the original and the clone
        while current is not None:
            cloned_node = current.next
            assert cloned_node is not None
            current.next = cloned_node.next

            next_original = cloned_node.next
            if next_original is not None:
                cloned_node.next = next_original.next

            current = current.next

        return cloned_head