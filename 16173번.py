# 1. 오른쪽, 아래쪽 가는 경우 스택에 저장해가면서 경우의 수 탐색
# 2. 스택이 비었다? -> 갈 수 있는 경우의 수 고갈 -> Hing


import sys

input = sys.stdin.readline

N = int(input())

ground = []

for _ in range(N):
    ground.append(list(map(int, input().split())))

# print(ground)



def find_way(map):
    ways = [['X', 0, 0]]
    x = 0
    y = 0
    dir = 'R'

    while True:
        cnt = map[y][x]
        
        # 종료 조건
        if cnt == -1:
                print('HaruHaru')
                break
        
        if dir == 'X' or cnt == 0:
            print('Hing')
            break


        # print(f'dir : {dir}, x : {x}, y : {y}, cnt : {cnt},\nways : {ways}\n')

        # 다음 동작 실행 함수
        way = move(dir, x, y, cnt)

        if way == 'R': # 오른쪽으로 간 경우
            ways.append(['D', x, y])
            x += cnt

        elif way == 'D': # 아래로 간 경우
            y += cnt
            dir = 'R'

        elif way == 'No way': # 이동하지 못한 경우
            dir, x, y = ways.pop()

        else:
            pass


# 방향, 숫자, 현재 좌표 주면 '이동'하는 함수 -> 어느 방향으로 가야할 지 판별
def move(dir, x, y, num):
    
    # 이동
    if dir == 'R':
        if 0 <= (x + num) and (x + num) <= (N-1):
            return 'R'
        elif 0 <= (y+num) and (y+num) <= (N-1):
            return 'D'
        return 'No way'
    
    elif dir == 'D':
        if 0 <= (y+num) and (y+num) <= (N-1):
            return 'D'
        return 'No way'
        
    else:
        return 'No way'
    


        
find_way(ground)
