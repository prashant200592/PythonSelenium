from selenium.webdriver.common.by import By

class LoginPageObject:
    # Locators
    textbox_username_name = "username"
    textbox_pwd_name = "password"
    button_login_xpath = "//button[@id='submit']"

    # Init method
    def __init__(self, driver):
        self.driver = driver

    # Action methods
    def set_username(self, username):
        user = self.driver.find_element(By.NAME,self.textbox_username_name)
        user.clear()
        user.send_keys(username)

    def set_password(self, pwd):
        passwd = self.driver.find_element(By.NAME,self.textbox_pwd_name)
        passwd.clear()
        passwd.send_keys(pwd)

    def click_login(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()
