# 1. 일단 수열의 크기 만큼 반복문 돌기
# 2. 숫자가 이전보다 작아졌으면 내리막, 커졌으면 오르막
# 3. 오르막일때는 시작점, 끝 점 체크, 내리막일때는 pass
# 4. 마지막 오르막 크기 중 max

n = int(input())
nums = list(map(int, input().split()))

start = 0
end = 0
result =[]
nums.append(0)  # 마지막 오르막 처리 위해서 0 추가

for i in range(n+1):
    
    if i == 0:
        start = nums[i]
        end = nums[i]
        continue

    if nums[i] > nums[i-1]:
        end = nums[i]

    else: 
        result.append(end - start)
        start = nums[i]
        end = nums[i]
        
print(max(result) if result else 0)



