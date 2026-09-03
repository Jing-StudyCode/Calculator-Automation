#项目配置的相关文件
import os
#获取项目路径[不同操作系统都可以获取] #也就是当前文件夹的路径
from faker import Faker

PATH = os.path.dirname(__file__)
#项目的地址[切换测试环境]
BASE_URL = "http://121.43.169.97:8081"
BACK_URL = "http://121.43.169.97:8082"
#人的信息
fk = Faker(locale="zh_CN")
#姓名、手机号、身份证
NAME = fk.kana_name()
PHONE = fk.phone_number()
CARD = fk.ssn()

