import json
import logging
import time

from selenium.webdriver.chrome.service import Service

from config import PATH
class DriverTools(object):
    driver = None
    @classmethod
    def get_driver(cls):
        if cls.dirver is None:
            path = r"D:\edg下载文件\chromedriver.exe"#定义驱动路径
            ser = Service(executable_path = path)#打开Chrome浏览器
            cls.driver.maximize_window()
            cls.driver.implicitly_wait(10)
        return cls.driver
    @classmethod
    def quit_driver(cls):
        if cls.driver is not None:
            time.sleep(2)
            cls.driver.quit()
            cls.driver = None
def read_json(file_name):
    data = []
    file_path = PATH + "/data/" + file_name
    with open(file_path,mode="r",encoding="utf-8") as f:
        # 读取json文件并解释为python对象
        tmp = json.load(f)
        for i in tmp:
            a = tuple(i.values())
            data.append(a)
        return data
class GetLog:
    _log = None
    @classmethod
    def get_log(cls):
        if cls._log is None:
            cls._log = logging.getLogger()
            cls._log.setLevel(logging.INFO)

            filename = PATH+"/log/"+"web.log"
            tf = logging.handles.TimedRotatingFileHandler(filename=filename,when="midnight",interval=1,backupCount=3,encoding="utf-8")
            fmt = "%(asctime)s %(levelname)s [%(filename)s(%(funcName)s:%(lineno)d)] - %(message)s"
            fm = logging.Formatter(fmt)
            tf.setFormatter(fm)
            cls._log.addHandler(tf)
        return cls._log
if __name__ == '__main__':
    print(read_json("login_data.json"))



