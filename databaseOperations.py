from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException, TimeoutException, ElementNotSelectableException, ElementNotInteractableException, ElementClickInterceptedException
import time

def chrome_setup():
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    ops = webdriver.ChromeOptions()
    ops.add_argument("--disable-notifications")
    driver = webdriver.Chrome(service=service_obj, options=ops)
    driver.implicitly_wait(10)
    return driver

driver = chrome_setup()
mywait = WebDriverWait(driver, 10,ignored_exceptions=[NoSuchElementException,
                                                      StaleElementReferenceException, WebDriverException,ElementNotSelectableException])
driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
driver.maximize_window()

import mysql.connector
try:
    mydb = mysql.connector.connect(host="localhost",port="3306",user="root",passwd="cde3$RFV",database="mydb")
    mycursor = mydb.cursor()
    #mycursor.execute("SELECT * FROM calfd;")
    select_all_query = "SELECT * FROM calfd;"
    #select_query = "SELECT principal FROM calfd WHERE per1=2;"
    #update_query = "UPDATE calfd SET per1=3 WHERE principal=50000;"
    mycursor.execute(select_all_query)
    #mydb.commit()

    for col in mycursor:
        principal_db = col[0]
        roi_db = col[1]
        per1_db = col[2]
        per2_db = col[3]
        frequency_db = col[4]
        matval_db = col[5]

        driver.find_element(By.XPATH,"//input[@id='principal']").send_keys(principal_db)
        driver.find_element(By.XPATH,"//input[@id='interest']").send_keys(roi_db)
        driver.find_element(By.XPATH,"//input[@id='tenure']").send_keys(per1_db)

        tenure_dropdown = driver.find_element(By.XPATH,"//select[@id='tenurePeriod']")
        per2 = Select(tenure_dropdown)
        per2.select_by_visible_text(per2_db)

        frequency_dropdown = driver.find_element(By.XPATH,"//select[@id='frequency']")
        frequency = Select(frequency_dropdown)
        frequency.select_by_visible_text(frequency_db)

        mywait.until(EC.element_to_be_clickable((By.XPATH,"//a[@href='javascript:void(0);']"))).click()

        matval = driver.find_element(By.XPATH,"//span[@id='resp_matval']")

        if float(matval.text) == float(matval_db):
            print("Test passed...")
        else:
            print("Test failed...")

        driver.find_element(By.XPATH,"//a[@onclick='javascript:reset_fdcalcfrm();']").click()



     
except:
    print("Connection unsuccessful...")

time.sleep(5)
driver.close()
print("Done!!!")