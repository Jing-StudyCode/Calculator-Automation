#创建一个空集合
# a = set()
# print(type(a))
# print(a)
#a = {}#表示的是空字典而不是集合
#创建非空集合
# a = {1,2,3,4,5}
# print(type(a))
# print(a)
#集合中也可以放不同的类型
# a = {2021,'dragon'}
# print(type(a))
# print(a)
#新增结合元素
#新增结合元素
#使用add方法可以将一个元素添加到集合中
# a = {1,2,3,4,5}
# a.add(6)
# print(a)
#使用update方法可以将多个元素添加到集合中
# a = {1,2,3,4,5,6}
# a.update({7,8,9,10})
# print(a)
#删除集合元素
#使用remove方法可以指定删除集合中特定值的元素
# a = {1,2,3,4,5,6,1}
# # a.remove(1)
# # print(a)
# a.remove(10)
# print(a)#不存在，会抛出异常
#discard方法也可以指定删除集合中特定值的元素,不存在不会抛出异常
# a = {1,2,3,4,5,6}
# # a.discard(4)
# # print(a)
# a.discard(7)
# print(a)
#pop方法
# a = {1,2,3,4,5,6}
# a.pop()
# print(a)
#查找集合元素
#使用in和in not操作符
# a = {1,2,3,4,5,6}
# print(1 in a)
# print(10 in a)
#遍历集合元素
#for循环遍历
#集合set是一个可迭代对象，可以直接用for循环对集合中的元素进行遍历
# a = {1,2,3,4}
# for elem in a:
#     print(elem)
#合并集合
#union方法
# a = {1,2,3}
# b = {4,5,6}
# c = a.union(b)
# print(a)
# print(b)
# print(c)
#可以把一个集合合并到另一个集合中
# a = {1,2,3}
# b = {4,5,6}
# a.update(b)
# print(a)
# print(b)
