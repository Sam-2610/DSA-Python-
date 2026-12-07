class Node:
    # Constructor to create a linked list node.
    def __init__(self, data, next = None):
        self.data = data
        self.next = next
 
class Solution:
    # Function to sort the linked list by relinking nodes.
    def sortList(self, head):
        # Return the same head for empty or single-node lists.
        if head is None or head.next is None:
            return head
 
        # Create dummy heads for the three value-based chains.
        zero_dummy = Node(0)
        one_dummy = Node(0)
        two_dummy = Node(0)
 
        # Tail references keep O(1) append operations for each chain.
        zero_tail = zero_dummy
        one_tail = one_dummy
        two_tail = two_dummy
        current = head
 
        # Detach each node and append into the matching list.
        while current is not None:
            # Save the next pointer before detaching the node.
            next_node = current.next
            current.next = None
 
            if current.data == 0:
                zero_tail.next = current
                zero_tail = zero_tail.next
            elif current.data == 1:
                one_tail.next = current
                one_tail = one_tail.next
            else:
                two_tail.next = current
                two_tail = two_tail.next
 
            current = next_node
 
        # Connect non-empty lists in sorted order.
        zero_tail.next = one_dummy.next if one_dummy.next is not None else two_dummy.next
        one_tail.next = two_dummy.next
        two_tail.next = None
 
        # Return the first non-empty chain as the final head.
        if zero_dummy.next is not None:
            return zero_dummy.next
        if one_dummy.next is not None:
            return one_dummy.next
        return two_dummy.next