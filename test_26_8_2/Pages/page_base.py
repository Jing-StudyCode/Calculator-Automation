from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from scripts.tools import GetLog


class Base_Page(object):
    def __init__(self,driver,timeout=10):
        self.driver = driver
        self.default_timeout = timeout

    def fd_element(self,loc):
        try:
            element = WebDriverWait(self.driver,self.default_timeout).until(EC.presence_of_element_located(loc))
            return element
        except Exception as e:
            GetLog.get_log().error(f"元素定位超时时，定位信息:{loc},错误详情:{e}")
            raise


