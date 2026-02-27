import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
location = os.getcwd()

#class TestDownload:
def test_chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    preferences = {"download.default_directory": location,"plugins.always_open_pdf_externally": True}
    ops = webdriver.ChromeOptions()
    ops.add_experimental_option("prefs", preferences)
    driver = webdriver.Chrome(service=service_obj,options=ops)
    return driver

driver = test_chrome_setup()
driver.get("https://testautomationpractice.blogspot.com/p/download-files_25.html")
driver.maximize_window()

driver.find_element(By.XPATH,"//button[text()='Download PDF File']").click()


time.sleep(3)

driver.close()


