# 1. 각 나라별 메달을 리스트로 처리한 뒤 sort하면 될 듯? -> 정렬까지는 성공.
# -> but k에 따른 나라 선택 및 그 나라의 등수 처리 어떻게 할꺼니?
# -> dic으로 해보자 -> dic 순서 x -> list 복귀
# 2. 같은 등수 처리 추가 필요


import sys

input = sys.stdin.readline

n, k = map(int, input().split())
teams = []

for i in range(n):
    teams.append(list(map(int, input().split())))

teams.sort(key = lambda x:(-x[1], -x[2], -x[3]))


rank = 1

for index, team in enumerate(teams):
    if index>0:
        if teams[index][1:4] == teams[index-1][1:4]: # 메달 개수 동일
            pass
        else:
            rank = index+1
    else:
        rank = index+1

    if team[0] == k: # k 국가 등수 출력
        print(rank)
        break

        




    