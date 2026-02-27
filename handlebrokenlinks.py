from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException
import time
import requests

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10, ignored_exceptions=[NoSuchElementException, ElementNotInteractableException])

driver.get("http://www.deadlinkcity.com/")
driver.maximize_window()
driver.implicitly_wait(10)

links = mywait.until(EC.presence_of_all_elements_located((By.XPATH, "//a")))
print("Total links: ",len(links))

count = 0

for link in links:
    #print(link.get_attribute("href"))
    url = link.get_attribute("href")
    try:
        res = requests.head(url)
    except:
        None
    if res.status_code >= 400:
        print(url, " is broken link.")
        count += 1
    else:
        print(url, " is valid link.")
print("Total broken links: ",count)


time.sleep(5)

driver.close()

print("Done!!!")

