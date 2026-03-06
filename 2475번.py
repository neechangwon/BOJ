# uniq_nums = list(input('').split())

# df_num = 0
    
# for num in uniq_nums:
#     df_num += int(num)**2

# df_num = df_num % 10
# print(df_num)


nums = map(int, input().split())
print(sum(n**2 for n in nums) % 10)