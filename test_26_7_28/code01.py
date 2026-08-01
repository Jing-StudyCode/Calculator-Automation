import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

path = r"D:\edg下载文件\chromedriver.exe"
ser = Service(executable_path = path) #Chrome浏览器驱动服务对象
driver = webdriver.Chrome(service=ser)
driver.get("http://121.43.169.97:8081/common/member/login")
#页面操作
driver.find_element(By.ID,"phone").send_keys("11120981901")
driver.find_element(By.ID,"password").send_keys("ZZ66666")
driver.find_element(By.ID,"verifycode").send_keys("8888")
driver.find_element(By.CSS_SELECTOR,"#get_phone_code").click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#phone_code").send_keys("666666")
driver.find_element(By.CSS_SELECTOR,"#reg_form > div.reg-cont > div:nth-child(6) > input").click()
time.sleep(2)
driver.quit()