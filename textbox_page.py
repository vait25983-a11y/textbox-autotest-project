from selenium.webdriver.common.by import By

class TextBoxPage:
    URL = "https://demoqa.com/text-box"

    def __init__(self, driver):
        self.driver = driver
        self.full_name_input = (By.ID, "userName")
        self.email_input = (By.ID, "userEmail")
        self.current_address = (By.ID, "currentAddress")
        self.submit_btn = (By.ID, "submit")
        self.output_name = (By.ID, "name")
        self.output_email = (By.ID, "email")

    def load_page(self):
        self.driver.get(self.URL)

    def fill_full_name(self, name):
        self.driver.find_element(*self.full_name_input).send_keys(name)

    def fill_email(self, email):
        self.driver.find_element(*self.email_input).send_keys(email)

    def fill_address(self, address):
        self.driver.find_element(*self.current_address).send_keys(address)

    def click_submit(self):
        element = self.driver.find_element(*self.submit_btn)
        self.driver.execute_script("arguments[0].click();", element)

    def get_output_name(self):
        text = self.driver.find_element(*self.output_name).text
        return text.replace("Name:", "").strip()

    def get_output_email(self):
        text = self.driver.find_element(*self.output_email).text
        return text.replace("Email:", "").strip()