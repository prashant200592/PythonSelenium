import pytest

class TestClass:
    @pytest.mark.sanity
    def test_LoginByEmail(self):
        assert 1==1

    @pytest.mark.sanity
    def test_LoginByFacebook(self):
        assert 1==1

    @pytest.mark.sanity
    def test_LoginByTwitter(self):
        assert 1==1

    @pytest.mark.regression
    def test_signUpByTwitter(self):
        assert 1==1

    @pytest.mark.regression
    def test_signUpByFacebook(self):
        assert 1==1

    @pytest.mark.regression
    @pytest.mark.sanity
    def test_signUpByEmail(self):
        assert 1==1

