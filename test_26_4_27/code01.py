# # student_id = 2101
# # student_name = 'zhangsan'
# # student_class = 12
# # student_score = 621.77
# # message = "我是%s,我的学号是：%d，我的班级是：%d" % (student_name,student_id,student_class)
# # print(message)
# num1 = 11
# num2 = 11.345
# print("数字宽度限制5，结果是：%5d" % num1)
# print("数字11宽度限制为2，结果是%2d" % num1)
# print("数字宽度限制为1，结果是：%d" % num1)
# print("数字11.345，限制宽度为2，小数精度为：3，结果是%2.3f" % num2)
# print("数字11.345，限制宽度为2，小数精度为2，结果是：%8.2f" % num2)
# name = "zhangsan"
# age = 18
# student_class = 12
# id = 123456
# print(f"我是{name}，年龄{age}，班级是{student_class},我的id是{id}")
#
# name = input("你叫什么名字")
# print("我知道了，你叫%s" %name)
# num = input("请告诉我你的银行卡密码：")
# # num = int(num)
# print("我知道了，你的银行卡密码是:%s" %num)
# bool_1 = True
# bool_2 = False
# print(f"bool_1的变量内容是：{bool_1},类型是:{type(bool_1)}")
# print(f"bool_2的变量的内容是:{bool_2},类型是:{type(bool_2)}")
# num1 = 10
# num2 = 10
# print(f"10 == 10的结果是:{num1 == num2}")
# num1 = 10
# num2 = 15
# print(f"10 != 15的结果是{num1 != num2}")
# name1 = "hello"
# name2 = "world"
# print(f"name1 == name2 结果是:{name1 == name2}")
# #判断大于、小于、大于等于、小于等于
# num1 = 10
# num2 = 5
# print(f"10 > 5结果是:{num1 > num2}")
# print(f"10 < 5结果是:{num1 < num2}")
# num1 = 10
# num2 = 11
# print(f"10 >= 11的结果是:{num1 >= num2}")
# print(f"10 <= 11的结果是:{num1 <= num2}")
# if判断语句
# age = 18
# print(f"我今年已经{age}岁了")
# if age >= 18:
#     print("我已经成年了")
#     print("即将步入大学生活")
# print("时间过得真快啊")
# age = 10
# if age >= 18:
#     print("我已经成年了")
#     print("我即将步入大学生活")
# print("时间过得真快啊")
# age = int(input("请输入你的年龄: "))
# if age >= 18:
#     print("你已成年，游玩需要买票，10元")
# print("祝您旅途愉快")
# print("欢迎来到黑马儿童乐园，儿童免费，成人收费")
# age = int(input("请输入你的年龄: "))
# if age >= 18:
#     print("您已成年，游玩需要补票10元")
# else:
#     print("您已成年，可以免费游玩")
# print("祝您旅途愉快")
print("欢迎来到黑马动物园")
height = int(input("请输入您的身高(cm)："))
if height > 120:
    print("您的身高超出120cm，游玩需要购票10元")
    print("祝您旅途愉快")
else:
    print("您的身高未超出120cm，可以免费游玩")
    print("祝您游玩愉快")