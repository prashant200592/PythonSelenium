from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
import os

from register_page_object import RegisterPageObject
#import time

class TestRegisterPage:

    def test_register_page(self):
        service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
        ops = webdriver.ChromeOptions()
        ops.add_argument("--disable-notifications")
        self.driver = webdriver.Chrome(service=service_obj,options=ops)
        self.driver.implicitly_wait(10)
        mywait = WebDriverWait(self.driver, 10, ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])
        self.driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")
        self.driver.maximize_window()

        self.rpo = RegisterPageObject(self.driver)

        self.rpo.select_gender("Male")
        self.rpo.enter_first_name("Prashant")
        self.rpo.enter_last_name("Pansare")
        self.rpo.enter_email("abc@gmail.com")
        self.rpo.enter_company_name("PSL")
        self.rpo.select_newsletter()
        self.rpo.set_password("12345678")
        self.rpo.set_confirm_password("12345678")
        self.rpo.click_register()


        try:
            #self.status = self.driver.find_element(By.XPATH,"//*[normalize-space()='Your registration completed']").is_displayed()
            #time.sleep(20)
            self.statusele = mywait.until(EC.presence_of_element_located((By.XPATH,"//*[normalize-space()='demo.nopcommerce.com needs to review the security of your connection before proceeding.']")))
            self.status = self.statusele.is_displayed()
            self.driver.save_screenshot(os.getcwd()+"/register.png")
            self.driver.close()
            assert self.status == True
        except:
            self.driver.close()
            assert False