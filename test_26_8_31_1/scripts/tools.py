import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service


class DriverTools(object):
    driver = None
    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            path = r"D:\edg下载文件\chromedriver.exe"
            ser = Service(executable_path=path)
            cls.driver = webdriver.Chrome(Service=ser)
            cls.driver.maximize_window()
            cls.driver.implicitly_wait(10)
        return cls.driver
    #退出浏览器驱动
    @classmethod
    def quit_driver(cls):
        if cls.driver is not None:
            time.sleep(2)
            cls.driver.quit()
            cls.driver = None



