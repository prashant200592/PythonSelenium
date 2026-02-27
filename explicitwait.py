from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, ElementNotVisibleException, \
    ElementNotSelectableException, ElementNotInteractableException, TimeoutException

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
mywait = WebDriverWait(driver,10, ignored_exceptions=[NoSuchElementException,
                                                      ElementNotInteractableException,
                                                      ElementNotVisibleException,
                                                      ElementNotSelectableException,
                                                      Exception,
                                                      TimeoutError,
                                                      TimeoutException])

driver.get("https://www.google.com")
driver.maximize_window()

searchbox = driver.find_element(By.XPATH, "//textarea[@name='q']")
searchbox.send_keys("Selenium")
searchbox.submit()

searched_item = mywait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Selenium']")))
searched_item.click()

driver.close()

print("Done!!!")

