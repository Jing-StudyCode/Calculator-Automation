#faker 模拟测试数据 pip install faker
#导包
from faker import Faker
#创建对象
fk = Faker('zh-CN')
#调用方法
print(fk.name())
print(fk.phone_number())
print(fk.ssn())