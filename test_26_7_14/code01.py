# #定义女人类
# #年龄不可访问
# #女人吃饭方法不可访问
# class Woman:
#     def __init__(self,age):
#         self.__age = age
#
#     def __eat(self):
#         print("吃太多，容易吃胖")
#
# W1 = Woman()
"""题目 2:用户信息管理-
设计一个User类,要求:企
● 实例属性:username(用户名)、password(密码)、email(邮箱)企
● 提供公共方法:←
○ 获取用户名和邮箱(不直接返回密码)企
0 修改密码(需要验证原密码是否正确,正确返回修改成功)企
修改邮箱(需要提供新邮箱并验证格式是否合法,简单验证含 @符号即可,
正确返回修改成功)企
0 检查密码(传入密码,返回是否与存储的密码匹配)企"""
class User:
    def __init__(self,username,password,email):
        """设置实例属性"""
        self.username = username
        self.password = password
        self.email = email
    def get_info(self):
        """获取用户名和邮箱"""
        info = {"用户名":self.username,"邮箱":self.email}
        return info
    def change_password(self,new_password):
        """修改密码"""
        if self.password == self.new_password:
            return "密码修改成功"
        else:
            return "密码修改失败"