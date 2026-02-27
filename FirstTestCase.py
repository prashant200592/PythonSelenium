from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
serv_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")

driver = webdriver.Chrome(service=serv_obj)
#driver = webdriver.Chrome()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

#driver.find_element(By.CSS_SELECTOR,"input.oxd[placeholder=Username]").send_keys("Admin")
#driver.find_element(By.CSS_SELECTOR,"input.oxd[placeholder=Password]").send_keys("admin123")
#driver.find_element(By.CSS_SELECTOR,"button.oxd-button").click()

act_title = driver.title
exp_title = "OrangeHRM"

if act_title == exp_title:
    print("Test Passed!")
else:
    print("Test Failed!")

driver.close()
