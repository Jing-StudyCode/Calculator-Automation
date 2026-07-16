#定义测试类，编写测试脚本
from api.calc import add


class TestAdd:
    def setup_method(self):
        print("打开计算器......")
    def teardown_method(self):
        print("关闭计算器......")
    #测试方法：测试用例
    def test_01_add_int(self):
        result = add(10, 20)#自动导包，alt+Enter
        print(f"计算结果:{result}")
        assert 30 == result
        # assert "admin" == "adminstrator"
    def test_02_add_float(self):
        result = add(10.1, 20.2)
        print(f"计算结果:{result}")
        assert 30.3 == result
    def test_03_add_zero(self):
        result = add(-10,0)
        print(f"计算结果：{result}")
        assert -10 == result