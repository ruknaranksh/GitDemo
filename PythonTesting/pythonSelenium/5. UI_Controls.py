import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

checkBoxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
print(len(checkBoxes))

for checkBox in checkBoxes:
    if checkBox.get_attribute("value") == "option2":
        checkBox.click()
        time.sleep(2)
        assert checkBox.is_selected()
        break


radioButtons = driver.find_elements(By.CSS_SELECTOR, "input[type='radio']")
radioButtons[2].click()
time.sleep(2)
assert radioButtons[2].is_selected()

assert driver.find_element(By.ID, "displayed-text").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()
assert driver.find_element(By.ID, "displayed-text").is_displayed()



driver.close()