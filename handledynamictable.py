from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException, TimeoutException
import time

ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=ops)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

trows = len(mywait.until(EC.presence_of_all_elements_located((By.XPATH,"//table[@id='taskTable']/tbody/tr"))))
print("Rows in the table: ",trows)

tcols = len(driver.find_elements(By.XPATH,"//table[@id='taskTable']/thead/tr/th"))
print("Columns in the table: ",tcols)

for i in range(1,trows+1):
    for j in range(1,tcols+1):
        data = driver.find_element(By.XPATH,"//table[@id='taskTable']/tbody/tr["+str(i)+"]/td["+str(j)+"]").text
        #print(data,end='     ')
    #print()
        if data == "Chrome":
            cpu = driver.find_element(By.XPATH,"//table[@id='taskTable']/tbody/tr["+str(i)+"]/td[2]").text
            print("Chrome is using: ",cpu)


time.sleep(3)
driver.close()

print("Done!!!")