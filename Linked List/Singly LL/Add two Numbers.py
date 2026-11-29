class Node:
    def __init__(self, data, next=None, back=None):
        self.data = data
        self.next = next
        self.back = back


def add_two_numbers(num1, num2):
    # Dummy node to simplify linked list construction
    dummy_head = Node(-1)
    current = dummy_head

    # Pointers to traverse both linked lists
    temp1 = num1
    temp2 = num2

    # Initialize carry
    carry = 0

    # Traverse while either list has nodes remaining
    while temp1 is not None or temp2 is not None:

        # Start with the carry from the previous addition
        sum = carry

        # Add the digit from the first linked list, if available
        if temp1 is not None:
            sum += temp1.data

        # Add the digit from the second linked list, if available
        if temp2 is not None:
            sum += temp2.data

        # Create a node containing the current digit
        new_Node = Node(sum % 10)

        # Calculate carry for the next iteration
        carry = sum // 10

        # Attach the new node to the result linked list
        current.next = new_Node
        current = current.next

        # Move to the next node in the first list
        if temp1 is not None:
            temp1 = temp1.next

        # Move to the next node in the second list
        if temp2 is not None:
            temp2 = temp2.next

    # If carry remains after processing both lists, add it
    if carry:
        new_Node = Node(carry)
        current.next = new_Node

    # Return the actual head, skipping the dummy node
    return dummy_head.next