from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains, Keys
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException
import time
import os
location = os.getcwd()

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    preferences = {"download.default_directory": location,"plugins.always_open_pdf_externally": True}
    ops = webdriver.ChromeOptions()
    ops.add_argument("--disable-notifications")
    #ops.add_argument("--headless")
    ops.add_experimental_option("prefs", preferences)
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj, options=ops)
    driver.implicitly_wait(10)
    return driver

driver = chrome_setup()
mywait = WebDriverWait(driver, 10,ignored_exceptions=[NoSuchElementException, StaleElementReferenceException, WebDriverException])


driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

driver.find_element(By.XPATH,"//span[@aria-label='Country']").click()
countries = mywait.until(EC.presence_of_all_elements_located((By.XPATH,"//ul[@id='select2-billing_country-results']/li")))
print("Total countries: {}".format(len(countries)))

for country in countries:
    if country.text=='India':
        country.click()
        break



time.sleep(3)
driver.close()

print("Done!!!")
