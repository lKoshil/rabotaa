def remove_duplicates(nums):
    unique = []
    for n in nums:
        if not unique or n != unique[-1]: unique.append(n)
    count = len(unique)
    return count, unique + [None] * (len(nums) - count)
