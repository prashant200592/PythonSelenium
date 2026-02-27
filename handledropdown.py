from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException
import time

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10, ignored_exceptions=[NoSuchElementException, StaleElementReferenceException])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.implicitly_wait(10)

country_dropdown = mywait.until(EC.presence_of_element_located((By.XPATH,"//select[@id='country']")))
#country_dropdown.click()
select_country = Select(country_dropdown)
select_country.select_by_visible_text("India")
#select_country.select_by_value("india")
#select_country.select_by_index(9)

all_options = select_country.options
print("Total dropdown options are: ",len(all_options))
for option in all_options:
    print(option.text)

#select_country.options[1].click()

#driver.find_element(By.XPATH,"//option[@value='china']").click()
opts = driver.find_elements(By.XPATH,"//select[@id='country']//option")
for opt in opts:
    if opt.text == "Japan":
        opt.click()
        break


time.sleep(5)
driver.close()

print("Done!!!")