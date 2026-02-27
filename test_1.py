from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, \
    ElementNotVisibleException

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10, ignored_exceptions=[Exception])

driver.get("https://www.google.com")
driver.maximize_window()

search_box = driver.find_element(By.XPATH,"//textarea[@name='q']")
search_box.send_keys("Selenium")
search_box.submit()

searched_element = mywait.until(EC.presence_of_element_located((By.XPATH,"//h3[text()='Selenium']")))


driver.close()

print("Done!!!")


