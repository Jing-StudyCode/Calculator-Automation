# #字符串的格式化
# student_id = 2101
# student_name = 'zhangsan'
# student_class = 12
# student_score = 621.77
# message = "我是%s,我的学号是:%d,我的班级是%d,我的成绩是：%f" % (student_name,student_class,student_class,student_score)
# print(message)
# num1 = 11
# num2 = 11.345
# print("数字11宽度限制5，结果是:%5d" % num1) #   11有三个空格，空格补齐整数位
# print("数字11宽度限制为2，结果是:%2d" % num1)#11
# print("数字11宽度限制为1，结果是:%d" % num1)#11  m比数字本身宽度小，不生效
# print("数字11.345限制宽度为2，小数精度为：3，结果是:%2.3f" % num2)#11.345
# print("数字11.345限制宽度为5，小数精度为：3，结果是:%5.2f" % num2)#11.35四舍五入
# print("数字是11.345限制宽度为：2，小数精度为：2，结果是:%8.2f" %num2)#三个空格补齐整数位
# print("数字是11.345，宽度限制为2，小数精度为5，结果是%2.5f" % num2)#11.34500
# #字符串格式化f"{}"
# name = "zhangsan"
# age = 18
# student_class = 12
# id = 123456
# print(f"我是{name},我的年龄是{age},我的班级是{student_class},我的学号是{id}")
# #表达式的格式化
# print("1*1的结果是:%d" % (1*1))
# print(f"1*2的结果是:{1*2}")
# print("字符串在python中的类型名是:%s" % type("字符串"))
# #练习
# name = "传智播客"
# stock_price = 19.99
# stock_code = "003032"
# stock_price_daily_growth_factor = 1.2
# growth_days = 7
# finally_stock_price = stock_price * stock_price_daily_growth_factor **growth_days
# print(f"公司：{name},股票代码:{stock_code},股票价格:{stock_price}")
# print("每日增长系数：%.1f,增长：%d天后，股价达到了:%.2f" % (stock_price_daily_growth_factor,growth_days,finally_stock_price))
name = input("你叫什么名字:")
print("我知道了，你叫%s" %name)
num = input("请告诉我你的银行卡密码:")
num = int(num) #强制类型转换，input输入的是字符串类型，将字符串类型转换成整型
print("我知道了，你的银行卡密码是:%d" %num)

