import os
#获取项目路径，[不同操作系统都可以获取]
import Faker as Faker

PATH = os.path.dirname(__file__)
#项目的地址[切换测试环境]
BASE_URL = "http://121.43.169.97:8081"
BACK_URL = "http://121.43.169.97:8082"
fk = Faker(locale="zh_CN")
#姓名，手机号，身份证
NAME = fk.name()
PHONE = fk.phone_number()
CARD = fk.ssn()
#借款人信息
USER = "18800002008"
PWD = "Aa123456"
#管理员信息
USERNAME = "admin"
PASSWORD = "HM_2025_test"
IMG_CODE = "8888"