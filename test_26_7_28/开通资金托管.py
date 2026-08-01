#从登录页面开通资金托管
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
fk = Faker('zh-CN')
path = r"D:\edg下载文件\chromedriver.exe"
ser = Service(executable_path = path) #Chrome浏览器驱动服务对象
driver = webdriver.Chrome(service=ser)
#登录页面
driver.get("http://121.43.169.97:8081/common/member/login")
driver.find_element(By.CSS_SELECTOR,"#keywords").send_keys("fk.phone_number()")
driver.find_element(By.CSS_SELECTOR,"#password").send_keys("ZZ66666")
driver.find_element(By.CSS_SELECTOR,"#login-btn").click()
time.sleep(3)
driver.find_element(By.LINK_TEXT,"立即开通").click()
time.sleep(3)
#开通窗口
# WebDriverWait(driver,10).until(EC.presence_of_element_located((By.LINK_TEXT,"立即开通"))).click()
driver.find_element(By.NAME,"realname").send_keys("fk.name()")
driver.find_element(By.NAME,"card_id").send_keys("fa.ssn()")
driver.find_element(By.CSS_SELECTOR,"#safeName > div:nth-child(5) > div > input").click()
driver.find_element(By.CSS_SELECTOR,"#successForm > input").click()
handles = driver.window_handles
driver.switch_to.window(handles[1])
result = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.CSS_SELECTOR,"body"))).text
assert "UserRegister OK" == result
driver.quit()