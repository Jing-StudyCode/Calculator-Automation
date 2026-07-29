import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

path = r"D:\edg下载文件\chromedriver.exe"
ser = Service(executable_path=path)
driver = webdriver.Chrome(service=ser)
driver.get("https://www.itheima.com/")
time.sleep(2)
driver.quit()