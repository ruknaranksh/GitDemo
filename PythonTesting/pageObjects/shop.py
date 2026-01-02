from selenium.webdriver.common.by import By

from pageObjects.checkout_confirmation import Checkout_Confirmation
from utils.browserUtils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.LINK_TEXT, "Shop")
        self.product_cards = (By.XPATH, "//div[@class='card h-100']")
        self.checkout_button = (By.XPATH, "//li[@class='nav-item active']/a")

    def add_product_to_cart(self,product_name):
        self.driver.find_element(*self.shop_link).click()

        ProductFrame = self.driver.find_elements(*self.product_cards)

        for product in ProductFrame:
            ProductName = product.find_element(By.XPATH, "div/h4/a").text
            if ProductName == "Blackberry":
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        return checkout_confirmation