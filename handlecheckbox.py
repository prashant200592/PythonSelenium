from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException
import time

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver, 10, ignored_exceptions=[NoSuchElementException, ElementNotInteractableException])


driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

checkboxes = driver.find_elements(By.XPATH,"//input[@type='checkbox' and @class='form-check-input']")
print("Checkboxes found: ", len(checkboxes))
# # select specific checkboxes
# for checkbox in checkboxes:
#     if checkbox.get_attribute('id') == 'saturday' or checkbox.get_attribute('id') == 'sunday':
#         checkbox.click()

## Select all checkboxes:
# for checkbox in checkboxes:
#     checkbox.click()

## Select last 2 checkboxes:
# for i in range(len(checkboxes)-2,len(checkboxes)):
#     checkboxes[i].click()

## Select first 2 checkboxes
for i in range(len(checkboxes)):
    if i <2:
        checkboxes[i].click()

time.sleep(2)

for i in range(len(checkboxes)):
    if checkboxes[i].is_selected():
        checkboxes[i].click()




time.sleep(5)

driver.close()
print("Done!!!")