import pytest

class TestClass:

    @pytest.fixture()                   # decorator
    def chrome_setup(self):
        print("Launching browser...")
        print("Opening application...")

    def test_Login(self,chrome_setup):
        print("This is Login Test...")
    def test_Search(self,chrome_setup):
        print("This is Search Test...")
    def test_Advancedsearch(self,chrome_setup):
        print("This is Advanced Search Test...")
