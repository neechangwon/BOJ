# 1. 괄호 문자열을 입력 받은 뒤 VPS인지 판별하는 함수 -> 입력 데이터만큼 함수 반복
# 2. 판별 함수 -> stack 사용, '(' 일때는 push, ')'일때는 top 에 있는 '('와 함께 pop


import sys
input = sys.stdin.readline

N = int(input())

def destinguish(parenth):
    stack = []
    for par in parenth:
        # print(f'stack : {stack}, par : {par}')
        if par == '(':
            stack.append(par)
        elif par == ')' and stack:
            if stack[-1] == '(':
                stack.pop()
        
        else:
            return False
    if stack:
        return False

        
    # print('True 직전')
    return True


for _ in range(N):
    string = input().rstrip()
    answer = destinguish(string)
    # print(answer)
    if answer:
        print('YES')
    else:
        print('NO')



