#定义注册页面对象：面向对象思想
#类：类名、属性、方法
#类名:Register
#属性:手机号、密码、验证码
#方法:输入...,点击...
#实例:通过类创建，类名()
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Register:
    def __init__(self,driver):
        #定义驱动的属性:传入任意的浏览器对象
        self.driver = driver
        """元素定位:属性"""
        self.phone = (By.ID,"phone")
        self.password = (By.ID,"password")
        self.verifycode = (By.ID,"verifycode")
        self.get_phone = (By.ID,"get_phone_code")
        self.phone_code = (By.ID,"phone_code")
        self.reg_btn = (By.CLASS_NAME,"lg-btn")
    def input_phone(self,phone):
        self.driver.find_element(*self.phone).send_keys("18800001009")
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.phone))
        element.clear()
        element.send_keys(phone)
    def input_password(self,password):
        """输入密码"""
        self.driver.find_element(*self.password).send_keys(password)
    def input_verifycode(self,verifycode="8888"):
        """输入图片验证码"""
        self.driver.find_element(*self.verifycode).send_keys(verifycode)
    def click_get_code(self):
        """点击获取验证码"""
        self.driver.find_element(*self.get_phone).click()
    def input_phone_code(self,phone_code="666666"):
        """输入短信验证码"""
        self.driver.find_element(*self.phone_code).send_keys(phone_code)
    def click_reg_btn(self):
        """点击注册按钮"""
        self.driver.find_element(*self.reg_btn).click()
    def register(self,phone,password,verifycode="8888",phone_code="666666"):
        """注册流程方法"""
        self.input_phone(phone)
        self.input_password(password)
        self.input_verifycode(verifycode)
        self.click_get_code()
        time.sleep(2)
        self.input_phone_code(phone_code)
        self.click_reg_btn()