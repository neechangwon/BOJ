import sys

input = sys.stdin.readline

class que:
    def __init__(self):
        self.q = []

    def push(self, X):
        self.q.append(X)

    def pop(self):
        print(self.q.pop(0) if self.q else -1)

    def size(self):
        print(len(self.q))

    def empty(self):
        print(0 if self.q else 1)

    def front(self):
        print(self.q[0] if self.q else -1)
    
    def back(self):
        print(self.q[-1] if self.q else -1)

N = int(input())

Q = que()

for _ in range(N):
    cmd = input().split()
    if (len(cmd) >= 2) and cmd[0] == 'push':
        Q.push(cmd[1])
    else:
        if cmd[0] == 'pop':
            Q.pop()
        elif cmd[0] == 'size':
            Q.size()
        elif cmd[0] == 'empty':
            Q.empty()
        elif cmd[0] == 'front':
            Q.front()
        elif cmd[0] == 'back':
            Q.back()
        else:
            pass
