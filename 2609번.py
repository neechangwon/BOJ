# 1. 최대공약수, 최소 공배수 구하기
# 2. 소인수 분해 후 구하기 -> 코드로 구현하면 너무 복잡
# 3. 유클리드 호제법


m,n = map(int, input().split())

def GCD(a,b):
    while b>0:
        a,b = b, a%b
    return a

cd = GCD(m, n)

print(f'{cd}\n{int(m*n/cd)}')

