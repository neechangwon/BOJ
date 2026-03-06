# 1. len 함수 시간 복잡도 O(1)
# 2. 길이 같은 경우 : 반복문 -> 첫 문자부터 유니코드 비교
# 3. 인덱스로 접근. 하나씩 옳은 위치만큼 앞으로 보내기 -> 삽입정렬
# 4. 문자끼리 같은 case도 처리 -> 마지막에 set로 처리 -> set는 순서가 없음...list로 처리하는게 맞을 듯

import sys

input = sys.stdin.readline

n = int(input())
words = set()   # 중복 처리

for i in range(n):
    words.add(input().strip())

words = list(words) 


words.sort(key= lambda x:(len(x), x))
    
for word in words:
    print(word)
    