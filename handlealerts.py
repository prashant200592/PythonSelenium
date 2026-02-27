from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, ElementNotInteractableException
import time

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException,ElementNotInteractableException])

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()
driver.implicitly_wait(10)

alert_button = mywait.until(EC.presence_of_element_located((By.XPATH,"//button[text()='Click for JS Alert']")))
alert_button.click()
time.sleep(2)
driver.switch_to.alert.accept()

result = driver.find_element(By.XPATH,"//p[@id='result' and text()='You successfully clicked an alert']")
print(result.text)
#print(driver.find_element(By.XPATH,"//p[@id='result' and text()='You successfully clicked an alert']").text)

driver.find_element(By.XPATH,"//button[normalize-space()='Click for JS Prompt']").click()
alert_window = driver.switch_to.alert
print(alert_window.text)
alert_window.send_keys("Welcome")
time.sleep(2)
alert_window.accept()
#alert_window.dismiss()

result_JS_Prompt = driver.find_element(By.XPATH, "//p[@id='result']")
print(result_JS_Prompt.text)

time.sleep(2)

## Handle authentication pop up: Inject username and password in the URL
driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
time.sleep(2)
#driver.switch_to.alert.dismiss()
print(driver.find_element(By.XPATH, "//p[normalize-space()='Congratulations! You must have the proper credentials.']").text)


time.sleep(5)
driver.close()

print("Done!!!")

