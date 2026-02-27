from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, ElementNotInteractableException, ElementNotVisibleException
import time


ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=ops)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException])

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

demo_frame = driver.find_element(By.XPATH,"//iframe[@class='demo-frame']")
driver.switch_to.frame(demo_frame)
datepicker = mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@id='datepicker']")))
##datepicker.click()
#datepicker.send_keys("11/18/2025")


year = "2026"
month = "November"
date = "19"

datepicker.click()

while True:
    mon = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text
    if mon==month and yr==year:
        break
    else:
        driver.find_element(By.XPATH,"//span[normalize-space()='Next']").click()    # Next arrow

dates = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")
for ele in dates:
    #print(ele.text)
    if ele.text == date:
        ele.click()
        break

print(datepicker.get_attribute('value'))

time.sleep(3)
driver.close()

print("Done!!!")