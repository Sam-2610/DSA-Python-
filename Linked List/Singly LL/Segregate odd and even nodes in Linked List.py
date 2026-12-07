from typing import List

class Node:
    def __init__(self, value: int, next_node= None):
        self.data = value
        self.next = next_node


class Solution:
    # Segregate nodes by relinking two stable chains in place.
    def segregate(self, head):
        # Return early for empty or single-node lists.
        if head is None or head.next is None:
            return head

        # Dummy head for the even chain.
        even_dummy = Node(0)

        # Dummy head for the odd chain.
        odd_dummy = Node(0)

        # Tail pointer for the even chain.
        even_tail = even_dummy

        # Tail pointer for the odd chain.
        odd_tail = odd_dummy

        # Current pointer scans the original chain.
        current = head

        # Traverse once and move nodes into the proper chain.
        while current is not None:
            # Store the next node before detaching the current node.
            front = current.next

            # Break the current link before appending.
            current.next = None

            # Append the node to the even chain when the value is even.
            if current.data % 2 == 0:
                even_tail.next = current
                even_tail = current
            else:
                # Append the node to the odd chain when the value is odd.
                odd_tail.next = current
                odd_tail = current

            # Move to the next original node.
            current = front

        # Join the even chain with the odd chain.
        even_tail.next = odd_dummy.next

        # Return the even-chain head when even nodes exist.
        if even_dummy.next is not None:
            return even_dummy.next

        # Return the odd-chain head when no even node exists.
        return odd_dummy.next


# Build a linked list from an array.
def build_list(values):
    dummy = Node(0)
    tail = dummy

    for value in values:
        tail.next = Node(value)
        tail = tail.next

    return dummy.next


# Print the linked list in one line.
def print_list(hea):
    result: List[str] = []

    while head is not None:
        result.append(str(head.data))
        head = head.next

    print(" ".join(result))


# Run the in-place solution on a hard-coded sample.
def main() -> None:
    values = [1, 2, 3, 4, 5, 6]
    head = build_list(values)

    solution = Solution()
    answer = solution.segregate(head)

    print_list(answer)


if __name__ == "__main__":
    main()
