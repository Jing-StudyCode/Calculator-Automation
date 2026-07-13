# class Person:
#     def __init__(self,name,weight):
#         self.name = name
#         self.weight = weight
#
#     def eat(self):
#         print(f"{self.name}喜欢美食")
#
#     def run(self):
#         print(f"{self.name}体重是{self.weight}喜欢跑步")
#
#
# p1 = Person("xiaowang","50kg")
# p1.eat()
# p1.run()

# class LoginPage():
#     def __init__(self,username,password,code):
#         self.username = username
#         self.password = password
#         self.verify_code = code
#
#
#     def login(self):
#         print(f"输入用户名：{self.username}")
#         print(f"输入密码:{self.password}")
#         print(f"输入验证码：{self.verify_code}")
#         print("点击登录")
#
# Page1 = LoginPage("admin","123456","8888")
# Page1.login()
#
# class Animal:
#     def sleep(self):
#         print("睡觉")
#
#
# class Dog(Animal):
#     def look_home(self):
#         print("看家")
# #
# # a1 = Animal()
# # a1.sleep()
#
# # dog1 = Dog()
# # dog1.eat()
# # dog1.look_home()
#
# dog1 = Dog()
# dog1.sleep()
# dog1.look_home()

# class person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def sleep(self):
#         print(f"{self.name}抱着枕头睡觉")
# class Programmer(person):
#     def __init__(self,name,age):
#         super().__init__(name,age)
#     def sleep(self):
#         print(f"{self.name}抱着电脑睡觉")
#
#
# programmer01 = Programmer("xiaohong",18)
# programmer01.sleep()

# class Dog(object):
#     def game(self):
#         print("在地上玩耍")
# class XiaoTianDog(Dog):
#     def game(self):
#         print("在天上玩耍")
# class Person(object):
#     def play_with_dog(self,dog):
#         dog.game()
# d1 = Dog()
# xtg = XiaoTianDog()
# # d1.game()
# # xtg.game()
# p1 = Person()
# p1.play_with_dog(d1)
# p1.play_with_dog(xtg)
class Tools:
    tool_count = 0
    def __init__(self):
        Tools.tool_count += 1
    @classmethod
    def show_tool_count(cls): #cls等价于类
        print(f"创建的对象个数是:{cls.tool_count}")

Tools.show_tool_count()
t1 = Tools()
t2 = Tools()
print(Tools.tool_count)
Tools.show_tool_count()

