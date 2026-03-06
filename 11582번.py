# 1. 합정렬
# 2. 입력 단계에서만 출력 조건 걸기

import sys

input = sys.stdin.readline

N = int(input())

group = list(map(int, input().split()))

K = int(input())

result = []


#분할
def merge_sort(arr):
    if len(arr) == 1:
        return arr
    
    
    mid = int(len(arr)/2)

    left = merge_sort(arr[:mid])
    
    right = merge_sort(arr[mid:])

    # print(left, right, arr)
    
    return merge(left, right)

#정복(정렬)
def merge(arr1, arr2):
    
    res = []
    i = j = 0

    while i < len(arr1) and j < len(arr2): # 대소비교
        if arr1[i] <= arr2[j]:
            res.append(arr1[i])
            i += 1
        else:
            res.append(arr2[j])
            j += 1


    # 남은 값들 뒤에 붙이기
    while i < len(arr1):    
        res.append(arr1[i])
        i += 1

    while j < len(arr2):
        res.append(arr2[j])
        j += 1        

    # 구하려는 조건 만족할 경우 result에 저장
    if len(res) == N//K:
        global result
        result += res
    
    return res


a = merge_sort(group)

print(*result) # 언패킹

# for i in result: 
#     print(i, end=' ')

# 파이썬에서는 \n 이 들어와야 버퍼에 있는 내용을 비우고, 출력함(flush) 여기서는 엔터키 입력이 안 된 상황이니 출력값이 없는 상황 발생.
# 해결책
# 1. 출력 값 안 나오면 print() 사용해서 버퍼에 있는 값 출력(flush)
# 2. print(i, end = ' ', flush = True) == \n 없어도 그냥 당장 출력해라
