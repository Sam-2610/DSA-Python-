class Solution:
    def findPairsWithGivenSum(self, head, target):
        answer = []
        if head is None:
            return answer

        left = head
        right = head

        # Move right to the last node
        while right.next is not None:
            right = right.next

        # Stop when the pointers meet or cross
        while left is not right and right.next is not left:
            current_sum = left.data + right.data

            if current_sum == target:
                answer.append([left.data, right.data])
                left = left.next
                right = right.prev
            elif current_sum < target:
                left = left.next
            else:
                right = right.prev

        return answer