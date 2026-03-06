# 1. 반복문
# 2. (x,y) 순으로 정렬 -> sort 이용하면 될 듯?



import sys

input = sys.stdin.readline

n = int(input())
loc = []

for i in range(n):
    loc.append(list(map(int, input().split())))
    
loc.sort(key = lambda x:(x[0], x[1]))

for x,y in loc:
    print(x,y)