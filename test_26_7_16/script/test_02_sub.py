from api.calc import sub


class TestSub:
    def test_01_sub_int(self):
        result = sub(20,10)
        print(f"计算结果:{result}")
        assert 10 == result
    def test_02_sub_float(self):
        result = sub(20.5,10.5)
        print(f"计算结果:{result}")
        assert 10 == result
