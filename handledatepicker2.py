from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException, TimeoutException, NoSuchAttributeException

import time

ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=ops)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException, StaleElementReferenceException, TimeoutException, NoSuchAttributeException])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

datepicker = mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@id='txtDate']")))
datepicker.click()

month_dropdown = driver.find_element(By.XPATH,"//select[@class='ui-datepicker-month']")
select_month = Select(month_dropdown)
select_month.select_by_value("4")

year_dropdown = driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year']")
select_year = Select(year_dropdown)
select_year.select_by_visible_text("2026")

date = "20"

dates = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for ele in dates:
    if ele.text == date:
        ele.click()
        break

print("Selected date is: ",datepicker.get_attribute("value"))

cookies = driver.get_cookies()
print(len(cookies))
for cookie in cookies:

    print(cookie)


time.sleep(3)
driver.close()
print("Done")