from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver import ActionChains, Keys
import time
import os
download_location = os.getcwd()
print(download_location)

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    preferences = {"download.default_directory": download_location}
    ops = webdriver.ChromeOptions()
    ops.add_experimental_option("prefs", preferences)
    ops.add_argument("--disable-notifications")

    driver = webdriver.Chrome(service=service_obj, options=ops)
    return driver

def edge_setup():
    from selenium.webdriver.edge.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/msedgedriver.exe")
    preferences = {"download.default_directory": download_location}
    ops = webdriver.EdgeOptions()
    ops.add_experimental_option("prefs", preferences)
    ops.add_argument("--disable-notifications")

    driver = webdriver.Edge(service=service_obj, options=ops)
    return driver

driver = edge_setup()
driver.get("https://testautomationpractice.blogspot.com/p/download-files_25.html")
driver.maximize_window()

driver.find_element(By.XPATH,"//textarea[@id='inputText']").send_keys("Test...")
driver.find_element(By.XPATH,"//button[@id='generateTxt' and text()='Generate and Download Text File']").click()
driver.find_element(By.XPATH,"//a[@id='txtDownloadLink']").click()



time.sleep(3)
#driver.close()

print("Done!!!")




