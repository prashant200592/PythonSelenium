from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")

driver  = webdriver.Chrome(service = service_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()



driver.close()

