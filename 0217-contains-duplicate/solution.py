def dup(nums):
    seen_values=set()
    for i in nums:
        if i in seen_values:
            return True
        else:
            seen_values.add(i)
    return False
