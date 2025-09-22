# choice = input('你大学期间认真学习了吗？(输入1表示是，输入0表示否)：')
# if choice == '1':
#     print('你将会找到一份好工作')
# elif choice == '0':
#     print('你将来会为此感到后悔')
# else:
#     print('你的输入有误')
#输入一个整数，判断是不是奇数
# a = int(input("请输入一个数字："))
# if a % 2 == 0:
#     print("a是偶数")
# else:
#     print("a是奇数")
#输入一个整数判断是负数还是奇数
# a = int(input("请输入一个数字:"))
# if a > 0:
#     print("a是整数")
# elif a < 0:
#     print("a是负数")
# else:
#     print("a既不是正数也不是负数")
#判断年份是否是闰年
# year = int(input("请输入一个年份："))
# if ((year % 4 == 0 and year % 100 != 0)or year % 400 == 0):
#     print("a是闰年")
# else:
#     print("a是平年")
# num1 = int(input("请输入一个整数:"))
# #这里的1是整数，因为上面的类型强制转换成int了，如果写成‘1’，这样带引号的1,就是字符串类型的，不会进入if语句
# if num1 == 1:
#     print("hello")
#     print("world")
# num2 = input("请输入一个整数:")
# #intput函数所有的返回值都是字符串类型，所以num2是字符串类型，右边‘1’也是字符串类型，这样才可以进行比较
# if num2 == '1':
#     print('hello')
#     print('world')
# num = input('请输入一个整数:')
# if num == '1':
#     print('hello')
# print("world")
# a = int(input("请输入一个数字："))
# b = int(input("请输入一个数字："))
# if a < b:
#     pass
# while a < b:
#     pass
# for x in range(10):
#     pass
# def func():
#     pass
# class MyClass():
#     pass
# n = 1
# while(n < 11):
#     print(n)
#     n += 1
# for i in range(1,11):
#     print(i)
# num = 1
# sum = 0
# while(num <= 100):
#     sum = sum + num
#     num += 1
# print(f'sum ={sum}')
# result = 1
# num = 1
# while(num <= 5):
#     result = result * num
#     num += 1
# print(f'result = {result}')
# num = 1
# sum = 0
# result = 1
# while(num <= 10):
#     result= result * num
#     sum = sum + result
#     num += 1
# print(f'sum = {sum}')
# for i in range(1,11):
#     print(i)
# for i in range(2,12,2):
#     print(i)
# for i in range(10,0,-2):
#     print(i)
# sum = 0
# for i in range(1,101):
#     sum = sum + i
# print(sum)