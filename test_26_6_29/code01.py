# def demo1(num):
#     if num ==11:
#         print("账号登录成功")
#     else:
#         print("登录失败")
# demo1(22)
# demo1(11)

# #缺省参数
# def demo1(name,age,sex="男"):
#     print("姓名:%s,年龄:%s,性别:%s"%(name,age,sex))
# demo1("小王",18,"女")
# demo1("小李",20)

# #多值参数
# """
# 定义一个函数sum_numbers,可以接收任意多个整数
# 多指参数可以是0个，也可以是很多个
# *args等价于a.b,c,d,e....
# """
# def sum_numbers(*args):
#     result = 0
#     for i in args:
#         result += i
#     return result
# # print(sum_numbers(1,2,3,4,5))
# # print(sum_numbers(2))
# # print(sum_numbers())
# # num = (1,2,3,4,5)
# # print(sum_numbers(*num)) #如果将多指参数当作整体，传递给函数，那么函数内部就可以通过*xxx来接收，这个过程叫解包
# list1=[1,2,3,4,5]
# print(sum_numbers(*list1))

# #加法计算
# def add(a,b):
#     return a + b
# #使用前提：函数必须有参数，函数必须有一个返回值
# #作用:简化函数的定义,作为其他方法的参数进行传递
# #匿名函数的定义
# result = lambda a,b: a + b
# print(result(10,20))
#
# # list1 = [22,11,33,24,21]
# # list1.sort(reverse = True)
# # print(list1)
# #reverse:控制排序升序
# #key:按照元素的哪个指标值进行排序--->按照年龄指标-->年龄对应值:字典变量['age']
# #按照年龄对用户信息数据进行排序-->先找出年龄信息，再进行排序，最后结合用户信息进行排队
# #需要任意一个字典，其次通过变量['age']获取年龄
# """
# 需求：
# 1. 已知用户信息如下：
# user_list = [
# {'name': '张三', 'age':22, 'title':'测试工程师'},
# {'name':'李四', 'age':24, 'title':'开发工程师'},
# {'name':'王五', 'age': 21,'title':'测试工程师'}
# ]
# """
# user_list = [
# {'name': '张三', 'age':22, 'title':'测试工程师'},
# {'name':'李四', 'age':24, 'title':'开发工程师'},
# {'name':'王五', 'age': 21,'title':'测试工程师'}
# ]
# values = lambda x: x['age']
# user_list.sort(key=values, reverse=True)
# user_list.sort(key=values, reverse=True)
# print(user_list)
# #需求：
# #1.获取用户从键盘输入的数据
# #2.转换数据类型为整数
# #3.数据转换类型正确时，输出数据内容
# #4.数据转换类型错误时，提示输入正确数据
# try:
#     num = int(input("请输入数据:"))
#     print(num)
# except:
#     print("请输入正确的数据:")
# #只捕获除数为0的异常
# try:
#     num = int(input("请输入整数："))
#     result = 8 / num
#     print(result)
# except ZeroDivisionError:
# #     print("除数不能为0")
# try:
#     num = int(input("请输入整数: "))
#     result = 8 / num
#     print(result)
# except Exception as e:
#     print(f"异常信息是:{e}")
# finally:
#     print("进程关闭，程序执行结束")
def input_password():
    password = input("请输入密码: ")
    if len(password) < 8:
        ex = Exception("密码长度不够8位")#通过异常类自定义创建异常对象
        raise ex #抛出异常
    else:
        return password
if __name__ == '__main__':
    try:
        print(input_password())
    except Exception as e:
        print(f"异常信息为:f{e}")