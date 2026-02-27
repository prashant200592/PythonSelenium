from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, ElementNotInteractableException
import time

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException,ElementNotInteractableException])

driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()

single_frame_link = mywait.until(EC.presence_of_element_located((By.XPATH,"//a[normalize-space()='Single Iframe']")))
single_frame_link.click()
driver.switch_to.frame("singleframe")
frame_text = driver.find_element(By.XPATH,"//input[@type='text']")
frame_text.send_keys("Single frame text...")
#print("Entered text: ",driver.find_element(By.XPATH,"//input[@type='text']").text)
driver.switch_to.default_content()

driver.find_element(By.XPATH,"//a[normalize-space()='Iframe with in an Iframe']").click()
outer_frame = driver.find_element(By.XPATH,"//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(outer_frame)
inner_frame = driver.find_element(By.XPATH,"//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(inner_frame)
driver.find_element(By.XPATH,"//input[@type='text']").send_keys("Nested frame text...")
driver.switch_to.parent_frame()         # Introduced in selenium 4
driver.switch_to.default_content()

time.sleep(5)

driver.close()

print("Done!!!")