from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")

driver = webdriver.Chrome(service=service_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

driver.find_element(By.ID,"name").send_keys("Prashant")
driver.find_element(By.ID,"email").send_keys("abc@gmail.com")
links = driver.find_elements(By.TAG_NAME,"a")
print("Total links present on the page: ",len(links))

driver.close()

print("Done!!!")