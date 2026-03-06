# 1. 문서처음부터 훑으면서 검색 단어 하나 씩 비교
# 2. 음...'최대'가 걸린다. 그냥 처음부터 일치하는대로 처리하면 최대가 안 나오는 경우가 있는 거려나? -> ㄴㄴ 그냥 쭉 비교해도 됨



words = input()
search = input()
count = 0

i = 0
j = 0

while i < len(words):
    
    # 1. 글자가 일치할 때
    if words[i] == search[j]:
        if j == len(search) - 1: # 단어 발견
            count += 1
            j = 0
            i += 1 
        else:   # 이어서 비교
            i += 1
            j += 1
            
    # 2. 글자가 일치하지 않을 때
    else:
        i = i - j + 1
        j = 0

print(count)


