# 1. 문제 핵심 : 소수 판별
# 2. 판별 어케 하지? -> n이라는 숫자가 주어지면 n보다 작은 모든 수들로 나누어보자


n = int(input())
nums = map(int, input().split())


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

count = 0

for num in nums:
    if is_prime(num):
        count += 1
print(count)