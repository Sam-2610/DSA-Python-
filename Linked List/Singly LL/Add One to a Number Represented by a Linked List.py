class Node:
    def __init__(self, value, next_node = None):
        self.data = value
        self.next = next_node


class Solution:
    def reverseList(self, head):
        prev = None
        current = head

        while current is not None:
            front = current.next
            current.next = prev
            prev = current
            current = front

        return prev

    # Add one to the linked-list number by reversing twice.
    def addOne(self, head):
        # Reverse so addition starts from the least significant digit.
        head = self.reverseList(head)

        carry = 1
        current = head
        prev = None

        # Stop once the carry is used up.
        while current is not None and carry > 0:
            current_sum = current.data + carry
            current.data = current_sum % 10
            carry = current_sum // 10
            prev = current
            current = current.next

        # Attach an extra node if carry remains after the last node.
        if carry > 0:
            if prev is None:
                head = Node(carry)
            else:
                prev.next = Node(carry)

        # Reverse again to restore the original digit order.
        return self.reverseList(head)