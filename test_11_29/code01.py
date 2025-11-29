# num = 1
# num += 1
# print("num += 1: ",num)
# num -= 1
# print("num -= 1: ",num)
# num *= 4
# print("num *= 4: ",num)
# num /= 2
# print("num /= 2: ", num)
# num = 3
# num %= 2
# print("num %= 2: ",num)
# num **= 2
# print("num **= 2 ",num)
# num = 9
# num //= 2
# print(num)
#通过占位符的形式，完成拼接
# name = "开心"
# message = "希望你%s快乐每一天" % name
# print(message)
# class_num = 57
# avg_salary = 16781
# message = "python大数据学科，北京%s，毕业平均工资:%s" % (class_num,avg_salary)
# print(message)
# name = "传智播客"
# stock_price = 19.99
# stock_code ="003032"
# stock_price_daily_growth_factor = 1.2
# growth_days = 7
# finally_stock_price = stock_price * stock_price_daily_growth_factor**growth_days
# print(f"公司:{name},股票代码:{stock_code},当前股价:{stock_price}")
# print("每日增长系数:%.1f,经过%d天的增长后，股价达到了:%.2f"%(stock_price_daily_growth_factor,growth_days,finally_stock_price))
# bool_1 = True
# bool_2 = False
# print(f"bool_1变量的内容是:{bool_1},类型是:{type(bool_1)}")
# print(f"bool_2变量的内容是:{bool_2},类型是:{type(bool_2)}")
# #比较运算符的使用
# num1 = 10
# num2 = 10
# print(f"10==10的结果是：{num1 == num2}")
# num1 = 10
# num2 = 15
# print(f"10 != 15的结果是：{num1 != num2}")
# name1 = "itcast"
# name2 = "itit"
# print(f"name1 == name2的结果是:{name1 == name2}")
# age = int(input("请输入你的年龄："))
# print("欢迎来到儿童游乐园，儿童免费，成人收费")
# if age >= 18:
#     print("您已成年，游玩需要补票10元")
# print("祝您游玩愉快")
# if int(input("请输入你的身高(cm)：")) < 120:
#     print("身高小于120cm,可以免费。")
# elif int(input("请输入你的VIP等级（1-5)：")) > 3:
#     print("VIP级别大于3,可以免费。")
# elif int(input("请告诉我今天几号:")) == 1:
#     print("今天是1号免费日,可以免费")
# else:
#     print("不好意思，条件都不满足，需要买票10元。")
# num = 10
# if int(input("请猜一个数字:")) == num:
#     print("恭喜第一次就猜对了")
# elif int(input("猜错了，再猜一次:")) == num:
#     print("猜对了")
# elif int(input("猜错了，最后再猜一次：")) == num:
#     print("恭喜，最后一次机会，猜对了")
# else:
#     print("Sorry 猜错啦")
# print("欢迎来到动物园")
# if int(input("输入你的身高:")) > 120:
#     print("你的身高大于120cm，不可以免费")
#     print("不过如果你的VIP等级高于3，可以免费游玩")
#     if int(input("请告诉我你的VIP级别：")) > 3:
#         print("恭喜你，你的VIP级别大于3，可以免费游玩。")
#     else:
#         print("Sorry,你需要补票10元。")
# else:
#     print("欢迎你小朋友，可以免费游玩。")
# print("公司要发礼物啦")
# age = int(input("请输入你的年龄："))
# if age >= 18 and age < 30:
#     worktime = int(input("请输入你的入职时间："))
#     level = int(input("请输入你的级别："))
#     if worktime >= 2 or level > 3:
#         print("恭喜你！可以获取公司礼物")
#     else:
#         print("不好意思，您的工作年限和职级都没有达到要求，不能发放礼物")
# else:
#     print("不好意思你的年龄不符合要求")
#
# age = int(input("请输入你的年龄："))
# year = int(input("请输入你的工作年限"))
# level = int(input("请输入你的工作级别"))
# if age >= 18:
#     print("你是成年人")
#     if age < 30:
#         print("你的年龄达标了")
#         if year > 2:
#             print("恭喜你，年龄和入职时间都达标，可以领取礼物")
#         elif level > 3:
#             print("恭喜你，年龄和级别达标，可以领取礼物")
#         else:
#             print("很遗憾，你的工作年限和级别都没有达标")
#     else:
#         print("不好意思，年龄太大了")
# else:
#     print("不好意思，小朋友不可以领取")
import random
num = random.randint(1,10)
print(num)
guess_num = int(input("请输入你猜测的数字："))
if num == guess_num:
    print("恭喜你，第一次就猜对了")
else:
    if num > guess_num:
        print("你猜小了")
    else:
        print("你猜大了")
    guess_num = int(input("请再次输入你猜测的数据:"))
    if num == guess_num:
        print("恭喜你，第二次就猜对了")
    else:
        if num > guess_num:
            print("你猜小了")
        else:
            print("你猜大了")
        guess_num = int(input("请最后一次输入你的数据："))
        if num == guess_num:
            print("恭喜你，最后一次猜对了")
        else:
            if num > guess_num:
                print("你猜小了")
            else:
                print("你猜大了")
            print("很遗憾，你的三次机会用完了")



