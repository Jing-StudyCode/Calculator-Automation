#按照pytest框架封装测试用例:批量执行生成报告
from Pages.page_register_ex import Register
from tools import DriverTools, GetLog


class TestRegister:
     def setup_method(self):
         """测试方法：初始化"""
         #创建浏览器对象
         dr = DriverTools.get_driver()
         #创建注册页面对象
         self.reg = Register(driver=dr)
         #调用方法
         self.reg.open_url()#打开注册页面
     def teardown_method(self):
         """测试方法：关闭浏览器"""
         DriverTools.quit_driver()
     def test_01_register_success(self):
     # 创建注册页面对象
        dr = DriverTools.get_driver()
        reg = Register(driver=dr)
        # 调用方法
        reg.open_url()  # 打开注册页面
        self.reg.register("18800002018", "Aa123456", "8888", "666666")
        # 打印结果
        result = reg.get_result_success_text()
        # print(f"注册结果:{result}")
        GetLog.get_log().info(f"注册结果:{result}")
        # 断言结果
        assert "注册成功" in result
        #截图
        reg.get_shot("reg_success.png")
        DriverTools.quit_driver()
     def test_02_register_fail_phone_exists(self):
         self.reg.register("18800002001","Aa123456","8888","666666")
         #获取结果
         result = self.reg.get_result_fail_text()
         print(f"注册结果:{result}")
         assert "注册抢88现金" in result

