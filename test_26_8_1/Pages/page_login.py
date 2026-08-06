from selenium.webdriver.common.by import By

from Pages.page_base import BasePage
from config import BASE_URL


class Login(BasePage):
    #定义登录url
    __login_url = BASE_URL + "/common/member/login"
    #定位元素
    __phone = (By.ID,"keywords")
    __password=(By.ID,"password")
    __login_btn = (By.ID,"login-btn")
    def open_url(self):
        """打开登陆页面"""
        self.driver.get(self.__login_url)
        def input_phone(self,phone):
            pass
        def input_password(self,password):
            self.base_input(self.__password,password)
        def click_login_btn(self):
            """点击登录按钮"""
            self.base_click(self.__login_btn)

        def get_result_success_text(self):
            return self.fd_element(self.__success_text).text
        def login(self,phone,password='Aa123456'):
            """登录业务"""
            self.input_phone(phone)
            self.inpput_password(password)
