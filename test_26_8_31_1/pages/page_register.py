from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Register:
    def __init__(self,driver,timeout=10):
        self.driver = driver
        self.default_timeout = timeout
        self.phone = (By.ID,"phone")
        self.password = (By.ID,"password")
        self.verifycode = (By.ID,"verifycode")
        self.get_phone = (By.ID,"get_phone_code")
        self.phone_code = (By.ID,"phone_code")
        self.reg_btn = (By.CLASS_NAME,"lg-btn")
    def input_phone(self,phone):
        self.driver.find_element(*self.phone).send_keys(phone)
        element = WebDriverWait(self.driver,self.default_timeout).until(EC.visibility_of_element_located(self,phone))
        element.clear()
        element.send_keys(phone)

