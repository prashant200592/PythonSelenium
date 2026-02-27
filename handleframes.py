from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException, \
    TimeoutException, ElementNotInteractableException
import time
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException,ElementNotInteractableException])

driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()
driver.implicitly_wait(10)

mywait.until(EC.presence_of_element_located((By.XPATH,"//a[normalize-space()='Single Iframe']"))).click()
frame = driver.find_element(By.XPATH,"//iframe[@id='singleframe']")
driver.switch_to.frame(frame)               # Web element of the frame
#driver.switch_to.frame("singleframe")      # ID of the frame
#driver.switch_to.frame("SingleFrame")      # Name of the frame
#driver.switch_to.frame(0)               # Index of the frame
frame_text = driver.find_element(By.XPATH, "//input[@type='text']")
frame_text.send_keys("Frame text...")
driver.switch_to.default_content()


time.sleep(5)

driver.close()

print("Done!!!")