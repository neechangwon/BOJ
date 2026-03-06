# cnn 필터 처리랑 비슷? mxn 이미지에 8x8 채널 돌린 뒤 최소값 출력 -> numpy -> 백준에서 사용 안 됨,,,
# 각 비교 시에 맨 좌측 위가 B일때와 W일때 두 가지 경우 나옴
# -> 각 비교 별 2 가지 케이스
# 마지막 최소 값 출력 -> min

import sys

input = sys.stdin.readline

M, N = map(int, input().split())

board = []
for _ in range(M):
    board.append(list(input().rstrip()))


# 8x8 체스판 만들기

a = list('BWBWBWBW')
b = list('WBWBWBWB')

channels = [[],[]]

for i in range(8):
    if i % 2 == 0:
        channels[0].append(a)
        channels[1].append(b)
    else:
        channels[0].append(b)
        channels[1].append(a)

# print(channels)



# 비교 시작

result = [] # 모든 비교 경우에서 다른 값 개수 저장

for j in range(8, M+1):
    for i in range(8, N+1):
        part = [row[i-8:i] for row in board[j-8:j]] # board에서 비교 군 자르기

        for channel in channels:
            count = 0
            
            for k in range(8):
                
                for l in range(8):
                    if channel[k][l] != part[k][l]:
                        count += 1
                    
            result.append(count)



print(min(result))
        


