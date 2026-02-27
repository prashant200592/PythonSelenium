import pytest
from selenium import webdriver

@pytest.fixture
def setup(browser):
    if browser == "chrome":
        from selenium.webdriver.chrome.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
        driver = webdriver.Chrome(service=service_obj)
        driver.implicitly_wait(10)

    elif browser == "edge":
        from selenium.webdriver.edge.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/msedgedriver.exe")
        driver = webdriver.Edge(service=service_obj)
        driver.implicitly_wait(10)

    elif browser == "firefox":
        from selenium.webdriver.firefox.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/geckodriver.exe")
        driver = webdriver.Firefox(service=service_obj)
        driver.implicitly_wait(10)

    return driver

def pytest_addoption(parser):       # Get value from command
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):               # Return browser value to setup method
    return request.config.getoption("--browser")


