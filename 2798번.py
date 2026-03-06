# 수 조합을 비교해야하는데 카드의 개수가 변수이니 조합 비교 횟수도 계속 변함. -> 무한 반복문
# 다 일일이 비교는 비효율적....뭔가 수학적으로 접근해야할 것 같다.

# 일단 반복문으로 모든 케이스 비교해보자
# 가장 가까운 값을 최신화하는 방법으로 모든 경우의 수 비교!


N, M = map(int, input().split())
num_list = list(map(int, input().split()))

Semi_M = 0

for i in range(N):
    sum1 = num_list[i]

    for j in range(i+1, N):
        if num_list[j] != num_list[i]:
            sum2 = sum1 + num_list[j]

            for k in range(j+1, N):
                if num_list[k] != num_list[i] and num_list[k] != num_list[j]:    # & 와 and 역할 다름 ( &는 비트 연산, and는 논리 연산 수행. 조건문에서 & 사용 시 비트 연산이 우선 수행될 수 있음 )
                    sum3 = sum2 + num_list[k]
                    if sum3 <= M and sum3 > Semi_M:
                        Semi_M = sum3

                        if Semi_M == M:
                            break
        if Semi_M == M:
            break

    if Semi_M == M:
        break
                    

# 같은 수가 여러 번 선택됨... -> if문 추가

print(Semi_M)