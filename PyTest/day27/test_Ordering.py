import pytest

class TestClass:

    @pytest.mark.fourth
    def test_SignUpByEmail4(self):
        print("Testing SignUpByEmail...")
        assert True==True

    @pytest.mark.fifth
    def test_SignUpByFacebook5(self):
        print("Testing SignUpByFacebook...")
        assert True==True

    @pytest.mark.third
    def test_SignUpByTwitter3(self):
        print("Testing SignUpByTwitter...")
        assert True==True

    @pytest.mark.first
    def test_LoginByFacebook1(self):
        print("Testing LoginByFacebook...")
        assert True==True

    @pytest.mark.second
    def test_LoginByTwitter2(self):
        print("Testing LoginByTwitter...")
        assert True==True

    @pytest.mark.sixth
    def test_LoginByEmail6(self):
        print("Testing LoginByEmail...")
        assert True==True
