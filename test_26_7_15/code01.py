class User:
    def __init__(self,username,password,email):
        self.username = username
        self.password = password
        self.email = email
    def get_info(self):
        """获取用户名和邮箱"""
        info = {"用户名":self.username, "邮箱":self.email}
        return info
    def change_password(self,new_password):
        if(len(new_password)>=6 and new_password.isalpha()==False and new_password.isdigit()==False):
            return "密码修改成功"
        else:
            return "密码修改失败"
    def change_email(self,new_email):
        if"@" in new_email:
            return "邮箱修改成功"
        else:
            return "邮箱修改失败"
    def change_username(self,new_password):
        if self.password == new_password
            return "和存储密码一致"
        else:
            return "和存储密码不一致"
u1 = User("张三","123456","zhangsan@163.com")
print(u1.get_info())
print(u1.change_password("1234567"))
print(u1.change_password("a1234567"))