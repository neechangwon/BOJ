import sys
from collections import Counter


input = sys.stdin.readline

N = int(input())

nums = []
for _ in range(N):
    nums.append(int(input()))

nums = dict(Counter(nums))
# nums = sorted(nums.items())
# print(type(nums))
# print(nums)

# print(f'nums : {nums}')
# result 
M = max(nums.values())
result = [k for k,v in nums.items() if M == v]

# print(max(nums, key=nums.get))

# print(f'result : {result}')
print(min(result))