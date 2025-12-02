# i = 0
# while i < 100:
#     i += 1
#     print(i)
# i = 0
# sum = 0
# while i < 100:
#     i += 1
#     sum += i
# print(sum)
# 无限次机会，直到猜中为之
# import random
# num = random.randint(1,100)
# count = 0
# # 通过一个布尔类型的变量，做循环是否继续的标记
# flag = True
# while flag:
#     guess_num = int(input("输入你猜测的数字："))
#     count += 1
#     if guess_num == num:
#         print("猜中了")
#         flag = False
#     else:
#         if guess_num > num:
#             print("猜大了")
#         else:
#             print("猜小了")
# print(f"你总共猜了{count}次")
#告白100天
# i = 0
# while i < 100:
#     i += 1
#     j = 1
#     while j <= 10:
#         print(f"送你的第{j}朵玫瑰")
#         j += 1
#     print("我宣你")
# print(f"坚持到第{i}天，成功了")
# i = 1
# while i <= 9:
#     j = 1
#     while j <= i:
#         print(f"{j} * {i} = {j*i}\t",end = '')
#         j += 1
#     print("\n")
#     i += 1
# a = "you are so beautiful!"
# count = 0
# for i in a:
#     if i == "a":
#         count += 1
# print(f"a一共出现了{count}次")
count = 0
for i in range(1,101):
    if i % 2 == 0:
        count += 1
print(f"偶数一共出现了{count}次")


