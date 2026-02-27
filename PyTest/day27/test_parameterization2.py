import pytest

class TestClass:
    @pytest.mark.parametrize("num1,num2",[(1,1),(1,2),(2,1),(2,2)])
    def test_calculations(self,num1,num2):
        assert num1==num2