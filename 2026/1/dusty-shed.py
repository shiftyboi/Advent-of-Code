import sys

with open(sys.argv[1]) as f:
    nums = f.read().split()
    nums = [int(x) for x in nums]

num_count = {}

for i in range(len(nums)):
    if not nums[i] in num_count:
        num_count[nums[i]] = 1
    else:
        num_count[nums[i]] += 1

sort = sorted(num_count.items(), key=lambda x: x[1]) # Gross
print(sort[-1][0]*sort[-2][0]*sort[-3][0])
print(sort[0][0]*sort[1][0]*sort[2][0]) # The entirety of part 2
