def singleNonDuplicate(self, nums):
    low, high = 0, len(nums) - 1

    while low < high:
        mid = low + (high - low) // 2

            # Align mid to the first index of a pair
        if mid % 2 == 1:
                mid -= 1

            # Pair is intact, so the single element is to the right
        if nums[mid] == nums[mid + 1]:
                low = mid + 2
        else:
                high = mid

    return nums[low]