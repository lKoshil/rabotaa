def search_range(nums, target):
    from bisect import bisect_left, bisect_right
    left = bisect_left(nums, target)
    if left == len(nums) or nums[left] != target: return [-1, -1]
    return [left, bisect_right(nums, target) - 1]
