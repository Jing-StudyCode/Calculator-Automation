#定义注册页面对象：面向对象思想
#类：类名、属性、方法
#类名:Register
#属性:手机号、密码、验证码
#方法:输入...,点击...
#实例:通过类创建，类名()
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from Pages.page_base import BasePage
from config import BASE_URL


class Register(BasePage):
    """注册页面封装"""
    """类属性：元素定位"""
    phone = (By.ID, "phone")
    password = (By.ID, "password")
    verifycode = (By.ID, "verifycode")
    get_phone = (By.ID, "get_phone_code")
    phone_code = (By.ID, "phone_code")
    reg_btn = (By.CLASS_NAME, "lg-btn")
    def open_url(self):
        """打开注册页面"""
        self.driver.get( BASE_URL+"/common/member/reg")
    def input_phone(self,phone):
        """输入手机号"""
        self.base_input(self.phone,phone)
    def input_password(self,password):
        """输入密码"""
        self.base_input(self.password,password)
    def input_verifycode(self,verifycode="8888"):
        """输入图片验证码"""
        self.base_input(self.input_verifycode,verifycode)
    def click_get_code(self):
        """点击获取验证码"""
        self.base_click(self.get_phone)
    def input_phone_code(self,phone_code="666666"):
        """输入短信验证码"""
        self.base_input(self.phone_code,phone_code)
    def click_reg_btn(self):
        """点击注册按钮"""
        self.base_click(self.reg_btn)
    def register(self,phone,password,verifycode="8888",phone_code="666666"):
        """注册流程方法"""
        self.input_phone(phone)
        self.input_password(password)
        self.input_verifycode(verifycode)
        self.click_get_code()
        self.input_phone_code(phone_code)
        self.click_reg_btn()