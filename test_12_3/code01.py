# for循环的嵌套
# i = 1
# for i in range(1,101):
#     print(f"今天是像小美表白的第{i}天,坚持")
#     for j in range(1,11):
#         print(f"送给小美的第{j}朵玫瑰花")
#     print(f"小美，我喜欢你的第{i}天")
# print(f"第{i}天，表白成功")
# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j}*{i} = {j * i:2}", end='\t')
#         j += 1
#     print()
# for i in range(1,6):
#     print("语句1")
#     continue
#     print("语句2")
# for i in range(1,6):
#     print("语句1")
#     for j in range(1,6):
#         print("语句2")
#         continue
#         print("语句3")
#     print("语句4")
# for i in range(1,101):
#     print("语句1")
#     break
#     print("语句2")
# print("语句3")
# money = 10000
# for i in range(1,21):
#     import random
#     score = random.randint(1,10)
#     if score < 5:
#         print(f"员工{i}绩效分{score},不满足，不发工资，下一位")
#         continue
#     if money >= 1000:
#         money -= 1000
#         print(f"员工{i},满足发放条件1000,公司账户余额:{money}")
#     else:
#         print(f"余额不足,当前余额:{money}元，不足以发工资，不发了，下个月再发")
#         break
#统计字符串的长度，不使用内置函数len()
# str1 = 'ithlll'
# str2 = 'itcast'
# str3 = 'python'
# count = 0
# for i in str1:
#     count += 1
# print(f"字符串{str1}的长度是：{count}")
#
# count =   0
# for i in str2:
#     count += 1
# print(f"字符串{str2}的长度是：{count}")
# count = 0
# for i in str3:
#     count += 1
# print(f"字符串str3的长度是：{count}")
# def my_len(data):
#     count = 0
#     for i in data:
#           count += 1
#     print(f"字符串{data}的长度是{count}")
# my_len(str1)
# my_len(str2)

# def cin():
#     print("欢迎来到python世界")
#     print("请出示您的代码")
# cin()
#带有参数的函数定义
# def add(x,y):
#     result = x + y
#     print(f"{x}+{y}的计算结果是:{result}")
# add(5,6)
