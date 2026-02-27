import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class TestLogin:
    @pytest.mark.parametrize("user,pwd", [("Admin","admin123"),("Adm","admin123"),("Admin","adm123"),("Adm","adm123")])
    def test_login_chrome(self,user,pwd):
        from selenium.webdriver.chrome.service import Service
        self.service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
        self.driver = webdriver.Chrome(service=self.service_obj)
        self.driver.implicitly_wait(10)
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        self.driver.maximize_window()

        self.driver.find_element(By.NAME,"username").send_keys(user)
        self.driver.find_element(By.NAME,"password").send_keys(pwd)
        self.driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()

        try:
            self.status=self.driver.find_element(By.XPATH,"//h6[normalize-space()='Dashboard']").is_displayed()
            self.driver.close()
            assert self.status == True
        except:
            self.driver.close()
            assert False