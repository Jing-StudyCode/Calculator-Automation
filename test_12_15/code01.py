# age = [21,25,21,23,22,20]
# age.append(31)
# print(age)
# age.extend([29,33,30])
# print(age)
# print(age[0])
# print(age[-1])
# print(age.index(21))
# def list_while_func():
#     mylist = ["hello world", "hello 2025", "hello"]
#     index = 0
#     while index < len(mylist):
#         element = mylist[index]
#         print(element)
#         index += 1
# list_while_func()
# def list_for_func():
#     my_list = [1,2,3,4,5]
#     for element in my_list:
#         print(f"列表的元素有:{element}")
#
# list_for_func()

# a = [1,2,3,4,5,6,7,8,9,10]
# c = []
# for i in a:
#     if i % 2 == 0:
#         c.append(i)
# print(c)
# a = [1,2,3,4,5,6,7,8,9,10]
# c = []
# i = 0
# while i < len(a):
#     if a[i] % 2 ==0:
#         c.append(a[i])
#     i += 1
# print(c)
#定义元组
# t1 = (1,"hello",True)
# t2 = ()
# t3 = tuple()
# print(f"t1的类型是：{type(t1)},内容是:{t1}")
# print(f"t2的类型是：{type(t2)},内容是:{t2}")
# print(f"t3的类型是：{type(t3)},内容是:{t3}")
# # 定义单个元素的元组，后面要多加一个逗号
# t4 = ("hello",)
# t5 = ((1,2,3),(4,5,6))
# num = t5[1][2]
# print(f"从嵌套元组中取出的数据是:{num}")
# t6 = ('hello','hello world','hello python',"hello","hello")
# index = t6.index('hello python')
# print(index)
# num = t6.count("hello")
# print(num)
# num = len(t6)
# index = 0
# t8 = ('hello','hello world','hello python',"hello","hello")
# # while index < len(t8):
# #     print(f"元组的元素有:{t8[index]}")
# #     index += 1
# for element in t8:
#     print(f"t8的元组的元素有:{element}")
# t9 = (1,2,['hello','candy'])
# print(f"t9的内容是:{t9}")
# t9[2][0] = "world"
# t9[2][1] = "best"
# print(f"t9的内容是{t9}")
student = ('周杰伦','11',['football','music'])
index = student.index('11')
print(index)
print(f"该学生的姓名是:{student[0]}")
student[2].remove('football')
print(student)
student[2].append('coding')
print(student)