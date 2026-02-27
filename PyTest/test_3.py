import pytest

class TestClass:

    @pytest.fixture()                   # Decorator
    def setup(self):
        print("Launching browser...")
        print("Opening Application...")     # Execute Before
        yield
        print("Closing Application...")     # Execute After
        print("Closing browser...")

    def test_Login(self,setup):
        print("Testing Login...")

    def test_Search(self,setup):
        print("Testing Search...")

    def test_Advancedsearch(self,setup):
        print("Testing AdvancedSearch...")

