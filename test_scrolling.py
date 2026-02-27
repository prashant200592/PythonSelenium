import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj)
    return driver

driver = test_chrome_setup()
driver.get("https://www.worldometers.info/geography/flags-of-the-world/")
driver.maximize_window()

ele = driver.find_element(By.XPATH,"//span[contains(text(),'India')]")
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
time.sleep(2)
driver.execute_script("window.scrollTo(0,-document.body.scrollHeight)")
time.sleep(2)
driver.execute_script("window.scrollBy(0,3000)","")
time.sleep(2)
driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
time.sleep(2)
driver.execute_script("arguments[0].scrollIntoView();",ele)
time.sleep(2)
value = driver.execute_script("return window.pageYOffset")
print("No of pixels moved: ",value)
time.sleep(2)


time.sleep(3)
driver.close()

print("Done!!!")
