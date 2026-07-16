import pytest

from api.calc import mul
@pytest.fixture
def open_close_calc():
    #前置操作
    print("开始计算")
    yield
    #后置操作
    print("结束计算")

class TestMul:
    def test_01_mul_int(self, open_close_calc):
        result = mul(10,20)
        print(f"计算结果:{result}")
        assert 200 == result
    def test_02_mul_float(self):
        result = mul(10.1, 20.2)
        print(f"计算结果为:{result}")
        assert 210.2 == result
    def test_03_mul_zero(self):
        result = mul(10,0)
        print(f"计算结果为:{result}")
        assert 0 == result