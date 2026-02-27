#import openpyxl
import XLUtils
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import time
import os



def chrome_setup():
    ops = webdriver.ChromeOptions()
    ops.add_argument('--disable-notifications')
    from selenium.webdriver.chrome.service import Service
    service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj,options=ops)
    driver.implicitly_wait(10)
    return driver

driver = chrome_setup()
mywait = WebDriverWait(driver, 10,ignored_exceptions=[NoSuchElementException])
driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india/fixed-deposit-calculator-SBI-BSB001.html")
driver.maximize_window()

#principal = driver.find_element(By.XPATH, "//input[@id='principal']")

#roi = driver.find_element(By.XPATH, "//input[@id='interest']")

# period = driver.find_element(By.XPATH, "//input[@id='tenure']")

# tenureperiod = driver.find_element(By.XPATH, "//select[@id='tenurePeriod']")
# tenureunit = Select(tenureperiod)
# days = tenureunit.select_by_visible_text("day(s)")
# months = tenureunit.select_by_visible_text("month(s)")
# years = tenureunit.select_by_visible_text("year(s)")

# frequrncy_dropdown = driver.find_element(By.XPATH,"//select[@id='frequency']")
# frequency = Select(frequrncy_dropdown)
# simpleinterest = frequency.select_by_visible_text("Simple Interest")

#calculate = driver.find_element(By.XPATH,"//img[@src='https://images.moneycontrol.com/images/mf_revamp/btn_calcutate.gif']")

#clear = driver.find_element(By.XPATH,"//img[@src='https://images.moneycontrol.com/images/mf_revamp/btn_clear.gif']")



path = os.getcwd()
file = path+"/GT_Contri.xlsx"
sheetName = "Calculator"

#workbook = openpyxl.Workbook(file)
rows = XLUtils.getRowCount(file,sheetName)
cols = XLUtils.getColumnCount(file,sheetName)
print("Rows: ",rows," Columns: ",cols)

for r in range(2,rows+1):
    principal_xl = XLUtils.readData(file,sheetName,r,1)
    roi_xl = XLUtils.readData(file,sheetName,r,2)
    period_xl = XLUtils.readData(file,sheetName,r,3)
    tenureunit_xl = XLUtils.readData(file,sheetName,r,4)
    frequecy_xl = XLUtils.readData(file,sheetName,r,5)
    matval_xl = XLUtils.readData(file,sheetName,r,6)

    driver.find_element(By.XPATH, "//input[@id='principal']").send_keys(principal_xl)
    driver.find_element(By.XPATH, "//input[@id='interest']").send_keys(roi_xl)
    driver.find_element(By.XPATH, "//input[@id='tenure']").send_keys(period_xl)

    tenureperiod = driver.find_element(By.XPATH, "//select[@id='tenurePeriod']")
    tenureunit = Select(tenureperiod)
    tenureunit.select_by_visible_text(tenureunit_xl)

    frequrncy_dropdown = driver.find_element(By.XPATH, "//select[@id='frequency']")
    frequency = Select(frequrncy_dropdown)
    frequency.select_by_visible_text(frequecy_xl)

    #driver.find_element(By.XPATH,"//a[@onclick='return getfdMatVal(this);']").click()
    mywait.until(EC.element_to_be_clickable((By.XPATH,"//a[@onclick='return getfdMatVal(this);']"))).click()
    time.sleep(2)

    matval = driver.find_element(By.XPATH, "//span[@id='resp_matval']")

    if float(matval.text) == float(matval_xl):
        print("Test passed...")
        XLUtils.writeData(file,sheetName,r,7,"Passed")
        XLUtils.fillGreenColor(file,sheetName,r,7)
    else:
        print("Test failed...")
        XLUtils.writeData(file, sheetName, r, 7, "Failed")
        XLUtils.fillRedColor(file,sheetName,r,7)

    driver.find_element(By.XPATH,"//a[@onclick='javascript:reset_fdcalcfrm();']").click()

time.sleep(2)
driver.close()

for r in range(1,rows+1):
    for c in range(1,cols+1):
        print(XLUtils.readData(file,sheetName,r,c),end='        ')
    print()


#time.sleep(5)


print("Done!!!")