


class ListNode:
    next: "ListNode | None"

    # Create a linked list node with the given data value.
    def __init__(self, data):
        self.data = data
        self.next = None


class Solution:

    # Find the first common node using a hash set.
    @staticmethod
    def getIntersectionNode(
        headA,
        headB
    ):

        # Store references of all nodes from the first list,
        # allowing constant average-time reference checks.
        visited = set()

        # Traverse the first linked list and store each node reference.
        first = headA

        while first is not None:
            visited.add(first)
            first = first.next

        # Traverse the second list and check whether each node
        # reference is already present in the first list.
        second = headB

        while second is not None:

            # The first node found in the set is the intersection node.
            if second in visited:
                return second

            second = second.next

        # No common node exists between the two lists.
        return None


