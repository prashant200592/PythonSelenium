from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException, TimeoutException
import time

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver, 10, ignored_exceptions=[NoSuchElementException, StaleElementReferenceException, WebDriverException])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

currentwindowhandle = driver.current_window_handle
print(currentwindowhandle)

new_tab = mywait.until(EC.presence_of_element_located((By.XPATH,"//button[normalize-space()='New Tab']")))
new_tab.click()

windowhandles = driver.window_handles
print(windowhandles)

parent_window = windowhandles[0]
child_window = windowhandles[1]

time.sleep(2)

driver.switch_to.window(child_window)
print("Title of the child window", driver.title)
driver.switch_to.window(parent_window)
print("Title of the parent window", driver.title)

driver.find_element(By.XPATH,"//input[@class='wikipedia-search-input']").send_keys("Selenium")
driver.find_element(By.XPATH,"//input[@type='submit']").click()

time.sleep(2)
driver.find_element(By.XPATH,"//a[text()='Selenium']").click()
driver.find_element(By.XPATH,"//a[text()='Selenium in biology']").click()
driver.find_element(By.XPATH,"//a[text()='Selenium (software)']").click()
driver.find_element(By.XPATH,"//a[text()='Selenium disulfide']").click()
driver.find_element(By.XPATH,"//a[normalize-space()='Selenium dioxide']").click()

windows = driver.window_handles
for window in windows:
    driver.switch_to.window(window)
    time.sleep(1)
    print("Title of the window is: ",driver.title)
    if driver.title == "www.pavantestingtools.com" or driver.title == "Selenium dioxide - Wikipedia":
        driver.close()


time.sleep(5)
#driver.close()

print("Done!!!")

