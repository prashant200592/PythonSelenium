from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://www.screener.in/screens/71064/all-stocks/")
driver.maximize_window()
driver.implicitly_wait(10)

text_msg = driver.find_element(By.XPATH,"//a[contains(text(),'Monotype India')]/self::a").text
print(text_msg)
text_msgs = driver.find_elements(By.XPATH,"//a[contains(text(),'Monotype India')]/self::a")
print(len(text_msgs))

ancestor = driver.find_element(By.XPATH,"//a[contains(text(),'Monotype India')]/ancestor::*").text
print(ancestor)
print("Done!!!")