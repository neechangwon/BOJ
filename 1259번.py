# 1. 입력 값 갯수 정해져 있지 x -> 무한 반복(0 나오면 break)
# 2. 길이가 짝수 x -> len 으로 break 조건 사용 -> len 함수의 메모리 사용량 -> 짝수도 가능
# 3. 그럼 판별은 어떻게 할 것 인가? -> 역순으로 만들어서 비교?!


while True:
    nums = input() # 굳이 숫자로 받을 필요 x
    
    if nums == '0':
        break
    
    l, r = 0, len(nums) -1

    while l < r:
        if nums[l] != nums[r]:
            answer = 'no'
            break
        else:
            answer = 'yes'

        l += 1
        r -= 1


    print(answer)
    # print('yes' if nums == nums[::-1] else 'no')