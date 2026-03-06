cases = []
while True:
    case = sorted(list(map(int, input().split())))
    if case == [0, 0, 0]:
        break
    
    cases.append(case)

for case in cases:
    if case[2]**2 == case[0]**2 + case[1]**2:
        print('right')
    else:
        print('wrong')

