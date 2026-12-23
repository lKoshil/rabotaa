def shift(s, nums):
    result = list(s); cumulative = 0
    for i, amount in enumerate(nums):
        cumulative = (cumulative + amount) % 26
        result[i] = chr((ord(s[i])-97+cumulative) % 26 + 97)
    return ''.join(result)
