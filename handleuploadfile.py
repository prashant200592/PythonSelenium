from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
download_location = os.getcwd()

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver import ChromeOptions
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    ops = ChromeOptions()
    preferences = {"download.default_directory": download_location}
    ops.add_experimental_option("prefs", preferences)

    driver = webdriver.Chrome(service=service_obj, options=ops)
    return driver

driver = chrome_setup()
driver.get("https://testautomationpractice.blogspot.com/p/download-files_25.html")
driver.maximize_window()


driver.find_element(By.XPATH,"//input[@id='singleFileInput']").send_keys("C:/Users/Megha Kadam/Downloads/info.txt")
driver.find_element(By.XPATH,"//button[@type='submit' and text()='Upload Single File']").click()

#driver.save_screenshot("C:/Users/Megha Kadam/PycharmProjects/Pythontraining/test.png")
# cookies = driver.get_cookies()
# print(len(cookies))

time.sleep(10)
driver.close()
print("Done!!!")

