from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException, Exception])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

## Target links
# links = driver.find_elements(By.XPATH, "//a[text()='Apple']/parent::div/child::a")
# print("Total target links: ", len(links))
#
# for link in links:
#     print(link.text)
#
# driver.find_element(By.LINK_TEXT,"Apple").click()
# driver.back()
#
# driver.implicitly_wait(10)
#
# driver.find_element(By.PARTIAL_LINK_TEXT,"Leno").click()

## All links:
#links = driver.find_elements(By.TAG_NAME, "a")
links = driver.find_elements(By.XPATH, "//a")
print("Total links on the page: ",len(links))

for link in links:
    print(link.text)



time.sleep(5)

driver.close()

print("Done!!!")


