#import pytest
from selenium import webdriver
from login_page_object import LoginPageObject

class TestLoginPage:

    def test_login_page(self):
        from selenium.webdriver.chrome.service import Service
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
        self.driver = webdriver.Chrome(service=service_obj)
        self.driver.implicitly_wait(10)
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        self.driver.maximize_window()

        self.lpo = LoginPageObject(self.driver)

        self.lpo.set_username("student")
        self.lpo.set_password("Password123")
        self.lpo.click_login()
        self.act_title = self.driver.title
        self.driver.close()
        assert self.act_title == "Logged In Successfully | Practice Test Automation"

