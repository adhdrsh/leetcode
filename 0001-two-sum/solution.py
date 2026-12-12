def two_sum(nums, target):
    read = {}
    for i, n in enumerate(nums):
        if (target - n) in read:
            return [read[target - n], i]
        read[n] = i