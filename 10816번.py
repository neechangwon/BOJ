# 1. count 함수 사용하면 바로 구현 가능하지 않을까?

import sys
from collections import Counter

input = sys.stdin.readline

_ = int(input())

cards = Counter(input().split())

_ = int(input())

mcards = input().split()

# result = ''
# for card in mcards:
#     result += ' ' + str(cards.count(card))
#     cards.replace(card, '')

# print(result.lstrip())

result = []
for card in mcards:
    result.append(cards[card])
    
print(*result)