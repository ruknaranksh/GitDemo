import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()

driver.find_element(By.XPATH,"//div[@class='tox-icon']").click()
time.sleep(2)
driver.switch_to.frame(driver.find_element(By.ID, "mce_0_ifr"))

driver.find_element(By.ID,"tinymce").clear()
driver.find_element(By.ID,"tinymce").send_keys("hello")

driver.switch_to.default_content()
print(driver.find_element(By.CSS_SELECTOR,"h3").text)

driver.close()
