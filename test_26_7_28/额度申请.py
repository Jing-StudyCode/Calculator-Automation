import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

path = r"D:\edg下载文件\chromedriver.exe"
ser = Service(executable_path = path) #Chrome浏览器驱动服务对象
driver = webdriver.Chrome(service=ser)
driver.maximize_window()
driver.get("http://121.43.169.97:8081/common/member/login")
#页面操作
driver.find_element(By.ID,"keywords").send_keys("18800001001")
driver.find_element(By.ID,"password").send_keys("Aa123456")
driver.find_element(By.ID,"login-btn").click()
# driver.find_element(By.XPATH,"//*[@id="mlayout"]/div[2]/div[2]/div[1]/a/em")
WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.XPATH,"//em[text()='借款账户']"))).click()
WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.LINK_TEXT,"申请额度"))).click()
driver.find_element(By.ID,"amount_account").send_keys("200000")
driver.find_element(By.NAME,"remark").send_keys("没有什么")
driver.find_element(By.ID,"verifycode").send_keys("8888")
driver.find_element(By.CSS_SELECTOR,"#mamountapply > div:nth-child(5) > input").click()
time.sleep(2)
driver.quit()


