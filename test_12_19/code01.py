# 位置参数,按照顺序和我们的参数依次进行比对
# def user_info(name,age,gender):
#     print(f"姓名是:{name},年龄是:{age},性别是:{gender}")
# user_info('小明',22,'男')
#关键字参数用健=值的形式去传参调用
# def user_info(name,age,gender):
#     print(f"姓名是:{name}，年龄是:{age},性别是:{gender}")
# user_info(name = '小王',age = 11,gender = '女')
# user_info(age = 19,name = '小乐',gender = '男')
# 缺省参数,为参数提供默认值，设置默认值都要在最后，也就是从右往左，是最右位
# def user_info(name,age,gender = '男'):
#     print(f"您的名字是{name},年龄是{age},性别是{gender}")
# user_info('Tom',20)
# user_info('Tom',18,'女')
# def user_info(*args):
#     print(f"args参数的类型是:{type(args)},内容是:{args}")
# user_info(1,2,3,'小明','男孩')
# def user_info(**kwargs):
#     print(f"args参数的类型是:{type(kwargs)},内容是:{kwargs}")
# user_info(name = '小王',age = 11,gender = '男孩')
# def test_func(compute):
#     result = compute(1,2)
#     print(f"compute的参数类型是:{type(compute)}")
#     print(f"计算结果:{result}")
# def compute(x,y):
#     return x + y
# test_func(compute)
def test_func(compute):
    result = compute(1,2)
    print(result)
test_func(lambda x,y: x + y)