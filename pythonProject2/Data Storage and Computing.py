# #字面量的书写形式
# print(100)  # 整数(int)
# print(3.14)  # 浮点数/小数(float)
# print(True)  # 布尔
# print(False)  # 布尔
# print("hello python")  # 字符串(str)
# print("-----------")  # 字符串(str)
# print(None)  #空值(NoneType)
# #布尔类型本质上也是整数类型
# print(False - 1)
# print(True + 1)

# #python是动态类型语言，一个变量是可以存储不同类型的数据的（但是项目开发中，推荐变量只存储一种类型的数据）
# num = 1114.1
# print(num)  # 1114.1
# num = num + 1
# print(num)  # 1115.1
# num = "ok"
# print(num)  # ok
# num = True
# print(num)  # True

# base = 20.7
# incr = 50
# print("未来第一个月的播放总量：", base+incr)  # 70.7
# print("未来第二个月的播放总量：", base+incr+incr)  # 120.7

# #创建临时变量C
# a = 10
# b = 20
# c = a  # c = 10
# a = b  # a = 20
# b = c  # b = 10
# print(a, b)

#创建一个临时变量d
# a, b, c = 100, 200, 300
# d = a
# a = b
# b = c
# c = d
# print(a, b, c)