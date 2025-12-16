#字符串也是一种数据容器
# my_str = "hello"
# value1 = my_str[1]
# value2 = my_str[-4]
# if value1 == value2:
#     print(value1)
# my_str = "hello world！"
# value2 = my_str.index("world")
# print(f"在字符串{my_str}中，world的下标是{value2}")
# my_str = "itheima itcast boxuegu"
# it_value = my_str.count("it")
# print(f"字符串{my_str}中存在的it个数是:{it_value}")
# new_my_str = my_str.replace(" ","|")
# print(f"原字符串{my_str}替换后成为:{new_my_str}")
# my_list = new_my_str.split("|")
# print(f"新字符串{new_my_str}分割后的列表为:{my_list}")
#对list进行切片，从1开始，4结束，步长为1
# my_list = [0,1,2,3,4,5,6]
# result1 = my_list[1:4]
# print(result1)
#从头开始，到最后结束，步长为1
# my_tuple = (1,2,3,4,5,6)
# result2 = my_tuple[:]#其实和结束不写表示从头到尾，步长为1可以省略
# print(result2)
# # 从头开始，到最后结束，步长为2
# my_str = "0123456"
# result3 = my_str[::2]
# print(result3)
# my_str = "万过薪月，员序程马黑来，nohtyP学"
# #倒序字符串，切片取出
# result1 = my_str[::-1][9:15]
# print(f"方式1的结果为:{result1}")
# #
# result2 = my_str[5:10][::-1]
# print(f"result2的结果为:{result2}")
# #
# my_str = "万过薪月,员序程马黑来,nohtyP学"
# result3 = my_str.split(",")[1].replace("来","")[::-1]
# print(f"result3的结果为：{result3}")
