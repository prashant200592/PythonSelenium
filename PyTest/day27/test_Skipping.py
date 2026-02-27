import pytest

class TestClass:

    def test_LoginByEmail(self):
        print("Testing LoginByEmail...")
        assert True==True

    def test_LoginByFacebook(self):
        print("Testing LoginByFacebook...")
        assert True==True

    def test_LoginByTwitter(self):
        print("Testing LoginByTwitter...")
        assert True==True

    @pytest.mark.skip(reason="SignUp")
    def test_SignUpByTwitter(self):
        print("Testing SignUpByTwitter...")
        assert True==True

    @pytest.mark.skip
    def test_SignUpByFacebook(self):
        print("Testing SignUpByFacebook...")
        assert True==True

    @pytest.mark.skip(reason="Duplicate")
    def test_SignUpByEmail(self):
        print("Testing SignUpByEmail...")
        assert True==True

