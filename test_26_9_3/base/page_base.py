import os

from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import PATH
from tools import GetLog


class BasePage(object):
    def __init__(self,driver,timeout=10):
        self.driver = driver
        self.default_timeout = timeout
    def fd_element(self,loc):
        """
               元素定位的公共方法
               :param loc: 元素定位方式及属性值
               :return: 定位到的元素
               """
        try:
            element = WebDriverWait(self.driver,self.default_timeout).until(EC.visibility_of_element_located(loc))
            return element
        except Exception as e:
            GetLog.get_log().error(f"元素定位超时，定位信息：{loc},错误详情:{e}")
            raise
    def get_shot(self,file_name):
        file_path = os.path.join(PATH,'img',file_name)
        self.driver.get_screenshot_as_file(file_path)
    def base_input(self,loc,text):
        """
                输入框输入公共方法
                :param loc: 元素定位方式及属性值
                :param text: 输入内容
                :return: 无
                """
        ele = self.fd_element(loc)
        ele.clear()
        ele.send_keys(text)
    def base_click(self,loc):
        """
              点击公共方法
              :param loc: 元素定位方式及属性值
              :return: 无
              """
        self.fd_element(loc).click()
    def base_click_special(self,loc):
        """
                点击方法:处理元素不可见的定位
                :param loc: 元素定位方式及属性值
                :return: 无
                """
        ele = WebDriverWait(self.driver,self.default_timeout).until(EC.presence_of_element_located(loc))
        ele.click()
    def base_switch_handle(self,loc):
        """
               切换多窗口并获取指定元素
               :param loc: 定位的元素信息
               :return: 第二个窗口的页面元素
               """
        WebDriverWait(self.driver,self.default_timeout).until(lambda x: len(x.window_handles) > 1)
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[1])
        element = self.fd_element(loc)
        return element
    def base_switch_frame(self,loc):
        """
               切换frame
               :param loc: frame的定位信息
               :return: 无
               """
        frame_ele = self.fd_element(loc)
        self.driver.switch_to.frame(frame_ele)
    def base_default_frame(self):
        """
               切换到默认frame
               :return: 无
               """
        self.driver.switch_to.default_content()
    def base_select_list(self,loc,text):
        """
               下拉框选择
               :param loc: 元素定位方式及属性值
               :param text: 选择下拉框中的文本
               :return: 无
               """
        ele = self.fd_element(loc)
        Select(ele).select_by_visible_text(text)




