from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj)
    driver.implicitly_wait(10)
    return driver

driver = chrome_setup()
driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

cookies = driver.get_cookies()
print("Total cookies: ",len(cookies))

for cookie in cookies:
    #print(cookie)
    print(cookie.get("name"),":",cookie.get("value"))

## Add Cookie
driver.add_cookie({"name":"c1","value":"v1"})
cookies = driver.get_cookies()
print("Total cookies: ",len(cookies))
for cookie in cookies:
    #print(cookie)
    print(cookie.get("name"),":",cookie.get("value"))

driver.delete_cookie("c1")
cookies = driver.get_cookies()
print("Total cookies: ",len(cookies))
for cookie in cookies:
    #print(cookie)
    print(cookie.get("name"),":",cookie.get("value"))

driver.delete_all_cookies()
cookies = driver.get_cookies()
print("Total cookies: ",len(cookies))
for cookie in cookies:
    print(cookie.get("name"),":",cookie.get("value"))



time.sleep(2)
driver.close()

print("Done!!!")