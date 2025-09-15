#列表
# #创建一个空列表
# a = []
# b = list()
# print(type(a))
# print(type(b))
#创建一个非空列表
# a = [1,2,3,4,5,6,]
# b = list([1,2,3,4,5,6])
# print(type(a))
# print(type(b))
# #遍历列表
# a = ([1,2,3,4,5,6])
# #for循环遍历列表元素下标
# # for i in range(len(a)):
# #     print(a[i])
# #for循环遍历列表中的可迭代对象
# for elem in a:
#     print(elem)
# # #while循环遍历
# # i = 0
# # while i < len(a):
# #     print(a[i])
# #     i+=1
# #新增列表元素
# a = [1,2,3,4,5,6,3]
# a.append(2026)
# print(a)
# a.insert(1,66)
# print(a)
# #删除列表元素
# a.pop()#默认删除末尾元素
# print(a)
# a.pop(1)#删除下标为1的元素
# print(a)
# a.remove(3)#删除列表元素3且删除的是列表中第一个出现的元素
# print(a)
# #合并列表元素
# a = [1,2,3,4,5,6]
# b = [7,8,9]
# # c = a+b
# # print(c)
# # a.extend(b)
# # print(a) 
# # print(b)
# # a = a+b
# # print(a)
# # print(b)
#查找列表元素
#in和not in
a = [1,2,3,4,5,6]
# print(1 in a)
# print(1 not in a)
print(a.index(3))
# print(a.index(100))#没有报错
