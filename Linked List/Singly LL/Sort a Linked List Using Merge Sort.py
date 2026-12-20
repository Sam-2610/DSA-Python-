class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def merge_lists(self, first, second):
        dummy = ListNode(0)
        tail = dummy

        while first is not None and second is not None:
            if first.val <= second.val:
                tail.next = first
                first = first.next
            else:
                tail.next = second
                second = second.next
            tail = tail.next

        # Attach whichever list still has nodes left
        tail.next = first if first is not None else second
        return dummy.next

    def split_list(self, head):
        slow = head
        fast = head.next

        # slow ends at the last node of the first half
        while fast is not None and fast.next is not None:
            assert slow.next is not None
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None
        return second

    def sortList(self, head):
        if head is None or head.next is None:
            return head

        second = self.split_list(head)
        left = self.sortList(head)
        right = self.sortList(second)

        return self.merge_lists(left, right)