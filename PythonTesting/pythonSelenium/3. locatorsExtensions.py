import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
driver.maximize_window()

driver.find_element(By.LINK_TEXT,"Forgot password?").click()

# This is going from parent tag to child tag using XPath
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
time.sleep(2)

# This is going from parent tag to child tag using CSS Selector
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Piyush@123")

driver.find_element(By.XPATH, "//form/div[3]/input").send_keys("Piyush@123")

driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()


time.sleep(2)
driver.close()