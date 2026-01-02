import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()

driver.find_element(By.LINK_TEXT,"Click Here").click()
windowName = driver.window_handles

driver.switch_to.window(windowName[1])
print(driver.find_element(By.TAG_NAME,"h3").text)
driver.close()

driver.switch_to.window(windowName[0])

assert "Opening a new window" == driver.find_element(By.TAG_NAME,"h3").text

driver.close()