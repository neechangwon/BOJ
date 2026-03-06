# 1. 스택 구현 -> 리스트

import sys
input = sys.stdin.readline

N = int(input())

def stack(arr, cmd, val = 0):  #comnd -> cmd, n -> val (n은 반복 횟수 의미로 쓰임 )
    if cmd == 'push':
        push(arr, val)

    elif cmd == 'pop':
        pop(arr)

    elif cmd == 'size':
        size(arr)

    elif cmd == 'empty':
        empty(arr)

    elif cmd == 'top':
        top(arr)

    else:
        print('오류')



def push(arr, val):
    arr.append(int(val))


def pop(arr):
    print(arr.pop() if arr else -1)


def size(arr):
    print(len(arr))


def empty(arr):
    print(0 if arr else 1)


def top(arr):
    print(arr[-1] if arr else -1)



st = [] # a -> st
for _ in range(N):
    command = input().split()
    # if len(command) == 2:
    #     stack(a, command[0], command[1])
    # else:
    #     stack(a, command[0])
    stack(st, *command)