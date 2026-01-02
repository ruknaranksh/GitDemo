from selenium import webdriver
import time

driver = webdriver.Chrome()
time.sleep(1)
driver.get("http://www.google.com")
time.sleep(1)