from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions
import time

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT,"Shop").click()
time.sleep(2)

ProductFrame = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

for product in ProductFrame:
    ProductName = product.find_element(By.XPATH, "div/h4/a").text
    if ProductName == "Blackberry":
        product.find_element(By.XPATH, "div/button").click()


driver.find_element(By.XPATH, "//li[@class='nav-item active']/a").click()

CheckoutButton = driver.find_elements(By.XPATH,"//tr/td/button[@type='button']")
for checkout in CheckoutButton:
    if checkout.text == "Checkout":
        checkout.click()

driver.find_element(By.ID,"country").send_keys("Ind")

wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"India")))
driver.find_element(By.LINK_TEXT,"India").click()

driver.find_element(By.XPATH,"//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.XPATH,"//input[@type='submit']").click()

SuccessText = driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']/strong").text
assert "Success!" in SuccessText
time.sleep(2)

driver.close()