from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains, Keys
import time
import os
location = os.getcwd()

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj)
    driver.implicitly_wait(10)
    return driver

driver = chrome_setup()
driver.get("https://www.google.com")
driver.maximize_window()

#driver.save_screenshot(location + "/test_google.png")
#driver.get_screenshot_as_file(location + "/test_google2.png")
#driver.get_screenshot_as_png()     ##>> Binary output
#driver.get_screenshot_as_base64()  ##>> Binary output

driver.find_element(By.XPATH,"//a[text()='About']").send_keys(Keys.CONTROL+Keys.RETURN)
windows = driver.window_handles
# for window in windows:
#     driver.switch_to.window(window)

driver.switch_to.window(windows[1])

driver.switch_to.new_window('tab')
driver.get("https://jqueryui.com/demos/")

driver.switch_to.new_window('window')
driver.get("https://www.moneycontrol.com/stocksmarketsindia/")
driver.maximize_window()


time.sleep(2)
driver.close()

print("Done!!!")