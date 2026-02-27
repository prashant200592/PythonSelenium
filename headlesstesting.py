import time

from selenium import webdriver
from selenium.webdriver.common.by import By

def headless_chrome():
    from selenium.webdriver.chrome.service import Service
    ops = webdriver.ChromeOptions()
    ops.add_argument("--headless")
    #ops.headless = True
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj,options=ops)
    return driver

driver = headless_chrome()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

print("Title is :", driver.title)
print("Page URL: ",driver.current_url)

time.sleep(3)
driver.close()
print("Done!!!")

