import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.implicitly_wait(10)

driver.get("https://www.google.com")
driver.maximize_window()

searchbox = driver.find_element(By.XPATH,"//textarea[@name='q']")
searchbox.send_keys("Selenium")
searchbox.submit()

time.sleep(5)
driver.find_element(By.XPATH,"//h3[text()='Selenium']").click()
print("Done!!!")
