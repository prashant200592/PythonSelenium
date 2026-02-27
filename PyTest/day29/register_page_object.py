from selenium.webdriver.common.by import By

class RegisterPageObject:
    # Locators
    radio_male_xpath = "//input[@id='gender-male']"
    radio_female_xpath = "//input[@id='gender-female']"
    textbox_firstname_xpath = "//input[@id='FirstName']"
    textbox_lastname_xpath = "//input[@id='LastName']"
    textbox_email_xpath = "//input[@id='Email']"
    textbox_company_xpath = "//input[@id='Company']"
    checkbox_newsletter_xpath = "//input[@id='NewsLetterSubscriptions_0__IsActive']"
    textbox_password_xpath = "//input[@id='Password']"
    textbox_confirmpassword_xpath = "//input[@id='ConfirmPassword']"
    button_register_xpath = "//button[@id='register-button']"

    # Init method
    def __init__(self, driver):
        self.driver = driver

    # Action methods
    def select_gender(self,gender):
        male = self.driver.find_element(By.XPATH, self.radio_male_xpath)
        female = self.driver.find_element(By.XPATH, self.radio_female_xpath)
        if gender == "Male":
            male.click()
        elif gender == "Female":
            female.click()
        else:
            print("Enter a correct gender.")

    def enter_first_name(self, firstname):
        first_name = self.driver.find_element(By.XPATH, self.textbox_firstname_xpath)
        first_name.send_keys(firstname)

    def enter_last_name(self, lastname):
        last_name = self.driver.find_element(By.XPATH, self.textbox_lastname_xpath)
        last_name.send_keys(lastname)

    def enter_email(self, email):
        mail = self.driver.find_element(By.XPATH, self.textbox_email_xpath)
        mail.send_keys(email)

    def enter_company_name(self, company_name):
        company = self.driver.find_element(By.XPATH, self.textbox_company_xpath)
        company.send_keys(company_name)

    def select_newsletter(self):
        newsletter = self.driver.find_element(By.XPATH, self.checkbox_newsletter_xpath)
        newsletter.click()

    def set_password(self, password):
        pwd = self.driver.find_element(By.XPATH, self.textbox_password_xpath)
        pwd.send_keys(password)

    def set_confirm_password(self, confirmpassword):
        cpwd = self.driver.find_element(By.XPATH, self.textbox_confirmpassword_xpath)
        cpwd.send_keys(confirmpassword)

    def click_register(self):
        self.driver.find_element(By.XPATH, self.button_register_xpath).click()
