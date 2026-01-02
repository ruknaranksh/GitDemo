from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserUtils import BrowserUtils


class Checkout_Confirmation(BrowserUtils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button = (By.XPATH, "//tr/td/button[@type='button']")
        self.country_input = (By.ID, "country")
        self.country_option = (By.LINK_TEXT, "India")
        self.checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit_button = (By.XPATH, "//input[@type='submit']")
        self.success_message = (By.XPATH, "//div[@class='alert alert-success alert-dismissible']/strong")




    def checkout(self):
        CheckoutButton = self.driver.find_elements(*self.checkout_button)
        for checkout in CheckoutButton:
            if checkout.text == "Checkout":
                checkout.click()


    def enter_delivery_address(self,countryName):

        self.driver.find_element(*self.country_input).send_keys(countryName)

        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country_option))
        self.driver.find_element(*self.country_option).click()

        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submit_button).click()


    def validate_order(self):
        SuccessText = self.driver.find_element(*self.success_message).text
        assert "Success!" in SuccessText

