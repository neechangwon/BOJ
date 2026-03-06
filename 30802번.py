# 2.3
# 1. 티셔츠 : 남아도 되지만, 부족하면 x -> 각 사이즈 별로 묶음 수 판별
# 2. 펜 : 인원 수에 맞게 묶음 시킨 뒤, 남은 개수 낱개로

# 참가자 수 : N, 사이즈별 신청자 수 : S,M,L,XL,XXL,XXXL, T, P
# 티셔츠 묶음 = S // T + 1, M // T + 1,.....XXXL // T + 1 -> 사이즈 별 수를 리스트로 받고 for문 돌려야겠다!
# 펜 묶음 = N // P , 펜 자루 = N % P


N = int(input())
sizes = list(map(int, input().split()))
T, P = map(int, input().split())


set = 0
for size in sizes:
    if size % T == 0:
        set += int(size/T)
    else:
        set += int(size / T) + 1


print(set)
print(N//P, N%P)

# 1차 시도 중 걸린 부분
# 1. 사이즈 별 묶음 수 정할 때 case 안 쪼개고 하는 방법에 너무 시간 소요

#gpt 답지 기반 개선점
# 1. / 로 float 만들고 다시 int 씌우는 것 보다는 바로 // 사용
# 2. set()을 나중에 사용하게 된다면 덮어씌어질 수 있음. 변수명 변경