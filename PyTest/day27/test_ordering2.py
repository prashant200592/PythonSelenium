import pytest

class TestClass:
    @pytest.mark.run(order=4)
    def test_LoginByEmail4(self):
        print("Testing LoginByEmail...")
        assert True==True

    @pytest.mark.run(order=1)
    def test_LoginByFacebook1(self):
        print("Testing LoginByFacebook...")
        assert True==True

    @pytest.mark.run(order=3)
    def test_LoginByTwitter3(self):
        print("Testing LoginByTwitter...")

    @pytest.mark.run(order=2)
    def test_LoginByInstagram2(self):
        print("Testing LoginByInstagram...")
        assert True==True