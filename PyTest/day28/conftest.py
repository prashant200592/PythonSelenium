import pytest
from selenium import webdriver


@pytest.fixture()
def setup(browser):
    driver = None
    if browser == "chrome":
        from selenium.webdriver.chrome.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
        driver = webdriver.Chrome(service=service_obj)
    elif browser == "edge":
        from selenium.webdriver.edge.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/msedgedriver.exe")
        driver = webdriver.Edge(service=service_obj)
    elif browser == "firefox":
        from selenium.webdriver.firefox.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/geckodriver.exe")
        options = webdriver.FirefoxOptions()
        options.binary_location = "C:/Program Files/Mozilla Firefox/firefox.exe"
        driver = webdriver.Firefox(service=service_obj, options=options)

    driver.implicitly_wait(10)
    return driver


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


# # Add metadata safely
# def pytest_configure(config):
#     if not hasattr(config, "_metadata"):
#         config._metadata = {}
#
#     config._metadata['Project Name'] = 'Test Project'
#     config._metadata['Module Name'] = 'Login Module'
#     config._metadata['Tester Name'] = 'Prashant'
#     config._metadata['Browser'] = config.getoption("--browser")


# # Optional: remove default metadata entries
# def pytest_metadata(metadata):
#     metadata.pop("Plugins", None)
#     metadata.pop("JAVA_HOME", None)

def pytest_metadata(metadata, config):
    # remove default keys you don't want
    metadata.pop("Plugins", None)
    metadata.pop("JAVA_HOME", None)

    # add your custom environment metadata
    metadata["Project Name"] = "Test Project"
    metadata["Module Name"] = "Login Module"
    metadata["Tester Name"] = "Prashant"
    metadata["Browser"] = config.getoption("--browser")



def pytest_html_report_title(report):
    report.title = "Automation Test Report"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        "Project: Test Project",
        "Module: Login Module",
        "Tester: Prashant"
    ])
