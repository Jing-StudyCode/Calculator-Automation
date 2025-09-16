#
# #键值对
# #创建一个空字典
# a = {}
# print(a)
# #创建一个非空字典
# a = {"name": 'Xiaohong', "age": 19, 'qq': 123456}
# #遍历字典
# # for key in a:
# #     print(key, a[key])
# # for key in a.keys():
# #     print(key)
# # for value in a.values():
# #     print(value)
# # for key,value in a.items():
# #     print(key,value)
# #增加字典元素
# a.update({'sex':'male'})
# for key in a.keys():
#     print(key, a[key])
# a['city'] = 'suzhou'
# for key in a.keys():
#     print(key,a[key])
# #查找字典元素
# #1) in 和 not in
# print('suzhou' in a)
# print('suzhou' not in a)
# print('city' in a)
# print('city' not in a)
# #get方法
# print(a.get('city'))
# print(a.get('suzhou'))
# #运用下标查找
# print(a['city'])
# #修改字典元素
# a['city'] = 'shenzhen'
# for key in a.keys():
#     print(key,a[key])
# #合并字典
# b = {'feeling':'happy','hobby':'reading'}
# for key in b.keys():
#     print(key,b[key])
# a.update(b)
# print('\n')
# for key,value in a.items():
#     print(key,value)
# print('\n')
# for key,value in b.items():
#     print(key,value)
# print(a)
# print(b)

# #列表(list)
# #列表是一种有序和可更改的集合，列表中允许存在重复的成员
# #空列表
# a = []
# print(type(a))
# print(a)
# #也可以通过list来创建一个列表
# a = list()
# print(type(a))
# print(a)
# #非空列表
# a = [1,2,3,4,5]
# b = list([1,2,3,4])
# print(type(a))
# print(type(b))
# print(a)
# print(b)
# #列表中存放的元素可以是不同类型的
# a = [1,'hello',[1,2,3,4,5,6],{'type':'dict'}]
# print(type(a))
# print(a)
# #新增列表元素
# #append
# a = [1,2,3,4]
# a.append(2025)
# a.append('hello')
# print(a)
# #insert方法
# #使用insert方法可以在指定下标新增位置元素
# a = [1,2,3,5,4,5,6]
# a.insert(1,5)
# a.insert(122,'hello')
# print(a)
# #删除列表元素
# #删除末尾元素
# a.pop()
# print(a)
# #删除指定下标元素
# a.pop(1)
# print(a)
# #使用remove方法可以删除指定列表中特定值的元素且只删除第一次出现的元素
# a.remove(1)
# print(a)
# a.remove(5)
# print(a)
# #查找列表元素
# # (in 和in not)
# a = [1,2,3,4,5,6]
# print(1 in a)
# print(1 not in a)
# #index方法
# #可以判断某个元素是否在列表中存在
# print(a.index(3))
# #print(a.index(11))#不存在抛出异常
# #下标访问列表元素
# print(a[2])
# a[2] = 100
# print(a)
# #负索引（-1，-2，-3......)
# print(a[-1])
#遍历列表元素
#for循环
# a = [1,2,3,4,5,6,]
# for elem in a:
#     print(elem)
#下面的方法不会修改列表元素的值
# for elem in a:
#     print(elem)
#     elem = elem + 10
# print(a)
#使用for循环遍历列表下标元素,然后以下标的方式依次遍历列表中的元素
# a = [1,2,3,4]
# for i in range(len(a)):
#     print(a[i])
#     a[i] = a[i] + 10
# print(a)
# #while循环遍历
# a = [1,2,3,4,5,6]
# i = 0
# while i < len(a):
#     print(a[i])
#     i += 1
# #子列表提取[起始下标:结束下标]
# a = [1,2,3,4,5,6]
# print(a[1:3])#前闭后开
# print(a[0:])
# print(a[:5])
# print(a[:])
# print(a[::1])
# print(a[::2])
# print(a[:-1:2])
# #下标超出有限范围，程序不会抛出异常，而是尽可能把符合要求的元素提取出来
# print(a[1:100])
#拼接列表
# a = [1,2,3]
# b = [4,5,6]
# c = a + b
# print(a)
# print(b)
# print(c)
# # a.extend(b)
# # print(a)
# # print(b)
# a += b
# print(a)
# print(b)