# class Coder:
#     def __init__(self,money):
#         self.__money = money
#     def sleep(self):
#         print("做梦中，梦到赚了{self.__money*10000}美元")
#     def __imagine(self):
#         print("幻想上月球...")
# class Rookie(Coder):
#     def work(self):
#         #继承具有传递性，但是私有的属性和方法不能被继承
#         print(f"开始工作，努力赚钱")
# class God(Coder):
#     def work(self):
#         super().work()
#         print("开始工作，并且努力工作，目前赚了1000美元")
# if __name__ == '__main__':
#     c1 = Coder(100)
#     c1.sleep()
# class Book:
#     def __init__(self,title,author,is_borrowed = False):
#         self.title = title
#         self.author = author
#         self.is_borrowed = is_borrowed #False未借出
#     def get_info(self):
#         return{
#             'title':self.title,
#             'author':self.author,
#             'is_borrowed':self.is_borrowed
#         }
#     def borrow(self):
#         if not self.is_borrowed:
#             #修改状态为已借出
#             self.is_borrowed = True
#             return True
#         else:
#             return False
#
#     def return_book(self):
#         if self.is_borrowed:
#             #改状态为未借出：False
#             self.is_borrowed = False
#             return True
#         else:
#             return False
"""需求:设计 SweetPotato 地瓜类
1. 地瓜有两个实例属性:

状态 state:初始状态为'生的'

烧烤总时间 cooked_time:初始时间为0

2. 定义 cook 方法,形参为time,传入本次烧烤时间
1. 使用 烧烤总时间 对 本次烧烤时间 进行 累加,得到最新烧烤时间
2. 根据 烧烤总时间,设置地瓜的状态:
0 <= 烧烤总时间<3:生的

3 <= 烧烤总时间<6:
半生不熟

6 <= 烧烤总时间<8:熟了

大于等于8:烤糊了

# 3. 创建对象,调用方法,验证结果"""
# class SweetPotato:
#     def __init__(self,state,cooked_time):
#         self.state = state
#         self.cooked_time = cooked_time
#     def cook(self,time):
#         latest_cooked_time = self.cooked_time+self.cooked_time
#
#     def State(self,cooked_time):
#         if cooked_time >=0 and cooked_time < 3:
#             print("地瓜是生的")
#         elif cooked_time >= 3 and cooked_time < 6:
#             print("地瓜是半生不熟的")
#         elif cooked_time >= 6 and cooked_time < 8:
#             print("地瓜熟了")
#         elif cooked_time >= 8:
#             print("烤糊了")

# class SweetPotato:
#     def __init__(self):
#         self.state = '生的'
#         self.cooked_time = 0
#     def cook(self,time):
#         self.cooked_time += time
#         if 0 <= self.cooked_time < 3:
#             self.state = '生的'
#         elif 3 <= self.cooked_time < 6:
#             self.state = '半生不熟'
#         elif 6 <= self.cooked_time < 8:
#             self.state = '熟了'
#         elif self.cooked_time >= 8:
#             self.state = '考糊了'
#         return self.state
# p = SweetPotato()
# print(p.cook(5))
# print(p.cook(3))
"""1. 公交车(Bus)包含类型(type_name),座位数(seat_count)
2. 乘客类(Person),拥有名字属性
3. 公交车支持上(add_bus)下(sub_bus)车,要求修改乘客列表(member_list)
4. 上下乘客后,要求打印输出车辆信息:类型,座位数,乘客列表
提示:上车需要判断是否有空余位置!"""

# class Person:
#     def __init__(self,name):
#         self.name = name
# p1 = Person('小王')
# P2 = Person('小张')
#
# class Bus:
#     def __init__(self,type_name,seat_count,member_list):
#         self.type_name = type_name
#         self.seat_count = seat_count#总座位数
#         self.free_count = seat_count#空闲座位数==初始座位数
#         self.member_list = member_list#成员表
#     def add_bus(self,person):
#         if len(self.member_list) < self.seat_count:
#             self.member_list.append(person)
#             self.free_count -= 1
#             print(f'{person.name}上车成功')
#         else:
#             print(f'{person.name}上车失败')
#     def sub_bus(self,person):
#         if len(self.member_list) > 0:
#             self.member_list.remove(p1)
#             self.free_count += 1
#             print(f"{person.name}下车成功")
#         else:
#             print(f'{person.name}下车失败')

