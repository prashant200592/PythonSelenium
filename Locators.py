from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service = service_obj)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

#By ID
#driver.find_element(By.ID,"small-searchterms").send_keys("iPhone 16")

#By Link Text
#driver.find_element(By.LINK_TEXT,"Register").click()
#driver.find_element(By.PARTIAL_LINK_TEXT,"Reg").click()

# By TAG_NAME
links = driver.find_elements(By.TAG_NAME,"a")
print("Total number of links on current page: ",len(links))

for i in links:
    print(i)

driver.close()



