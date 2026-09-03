import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from config import USER, PWD


@pytest.fixture
def web_driver():
    path = r"D:\edg下载文件\chromedriver.exe"
    ser = Service(excutable_path = path)
    driver = webdriver.Chrome(service = ser)
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    time.sleep(2)
    driver.quit()

@pytest.fixture
def a_login(webdriver,phone=USER,pwd=PWD):
    login_page = Login(web_driver)
