def dusty_shed(nums: list[int]) -> int:
    counts = {}

    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    common_three = sorted(counts, key=counts.get, reverse=True)[:3] # for exercise 2, change to [-3:] to get the three least common numbers
    return common_three[0] * common_three[1] * common_three[2]


with open("input.txt") as f:
    # Splits by any whitespace (spaces or newlines) and converts to int
    nums = [int(x) for x in f.read().split()]

print(dusty_shed(nums))
