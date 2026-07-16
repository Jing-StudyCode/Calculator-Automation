import pytest


@pytest.fixture
def open_close_calc():
    #前后操作
    print("开始计算1")
    yield
    #后置操作
    print("结束计算1")