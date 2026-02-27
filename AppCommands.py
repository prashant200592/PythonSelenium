import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service("D:/Python_Webdriver/WebDrivers/Drivers/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.implicitly_wait(10)

print(driver.title)
print(driver.current_url)
#print(driver.page_source)

source = driver.page_source
if "Download Files" in source:
    print("Download Files option available...")

links = driver.find_elements(By.TAG_NAME, "a")
print("Total links: ",len(links))

#searchbox = driver.find_element(By.XPATH,"//input[@class='wikipedia-search-input']")
#print("Searchbox displayed status : ",searchbox.is_displayed())
#print("Searchbox enabled status: ",searchbox.is_enabled())
#print("Searchbox selected status: ",searchbox.is_selected())


driver.find_element(By.ID,"name").send_keys("Prashant S Pansare")       #'Prashant S Pan' is sent: sleep/wait
entered_name = driver.find_element(By.XPATH,"//input[@id='name' or @placeholder='Enter Name']")
print("Entered name is: ",entered_name.get_attribute('value'))
#print("Text of name is: ",entered_name.text)

driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("abc@gmail.com")
driver.find_element(By.XPATH,"//input[@id='email']/following-sibling::input").send_keys("1234567890")

driver.find_element(By.CSS_SELECTOR, "textarea#textarea").send_keys("Warje, Pune, Maharashtra, 411058")

radio_male = driver.find_element(By.XPATH,"//input[@id='male']")
print("Radio button male selected status: ",radio_male.is_selected())
radio_male.click()
print("Radio button male selected status: ",radio_male.is_selected())



# driver.find_element(By.XPATH,"//a[text()='PlaywrightPractice']").click()
# driver.back()
# driver.forward()
# driver.back()
# driver.refresh()
# time.sleep(5)
#
# radio_male = driver.find_element(By.XPATH,"//input[@id='male']")
# print("Radio button male selected status: ",radio_male.is_selected())



time.sleep(5)
driver.close()

print("Form filled...")