# Definition for a multi-level linked list node.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.bottom = None


import heapq


class Solution:
    def flatten(self, root):
        # The counter breaks ties, since Node objects can't be compared
        heap = []
        order = 0

        horizontal = root
        while horizontal is not None:
            heapq.heappush(heap, (horizontal.data, order, horizontal))
            order += 1
            horizontal = horizontal.next

        dummy = Node(0)
        tail = dummy

        while heap:
            _, _, smallest = heapq.heappop(heap)

            # Push the next node from the same vertical list
            if smallest.bottom is not None:
                heapq.heappush(heap, (smallest.bottom.data, order, smallest.bottom))
                order += 1

            tail.bottom = smallest
            tail = tail.bottom

            # Clear the old horizontal link
            tail.next = None

        return dummy.bottom