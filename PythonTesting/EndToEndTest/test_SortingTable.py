import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


def test_sort(browserInstance):
    driver = browserInstance
    BrowserSortedVeggies = []
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.maximize_window()

    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
    time.sleep(2)

    VeggieWebElement = driver.find_elements(By.XPATH, "//tr/td[1]")
    for ele in VeggieWebElement:
        BrowserSortedVeggies.append(ele.text)

    print(BrowserSortedVeggies)

    NewBrowserSortedVeggies = BrowserSortedVeggies.copy()
    BrowserSortedVeggies.sort()

    assert BrowserSortedVeggies == NewBrowserSortedVeggies
