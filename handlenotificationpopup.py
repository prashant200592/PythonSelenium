from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import time

ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=ops)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException])

driver.get("https://whatmylocation.com/")
driver.maximize_window()



time.sleep(3)

driver.close()

print("Done!!!")

