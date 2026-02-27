from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException
import time

ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=ops)
driver.implicitly_wait(10)
mywait = WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,StaleElementReferenceException,WebDriverException])

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# trows = mywait.until(EC.presence_of_all_elements_located((By.XPATH,"//table[@name='BookTable']/tbody/tr")))
# print("Total rows in the table: ",len(trows))
#
# tcols = driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr[1]/th")
# print("Total columns in the table: ",len(tcols))
#
# #print(driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr[5]/td[3]").text)
# for i in range(2,len(trows)+1):
#     for j in range(1,len(tcols)+1):
#         data = driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(i)+"]/td["+str(j)+"]").text
#         print(data, end='     ')
#     print()

## Get deata from table based on condition

trows = mywait.until(EC.presence_of_all_elements_located((By.XPATH, "//table[@name='BookTable']//tr")))
print("Toatal rows in the table are: ",len(trows))
tcols = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr[1]/th")
print("Toatal columns in the table are: ",len(tcols))

for i in range(2,len(trows)+1):
    auther = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(i)+"]/td[2]").text
    if auther == 'Mukesh':
        book = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(i)+"]/td[1]").text
        price = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(i)+"]/td[4]").text
        print("{} had written book {} which costs {}.".format(auther,book,price))

time.sleep(3)
driver.close()

print("Done!!!")