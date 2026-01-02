import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# id, xpath, cssselector, classname, name, linktext
driver.find_element(By.NAME, "email").send_keys("piyush@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("Piyush")

driver.find_element(By.ID, "exampleCheck1").click()

# we can use id as CSS Selector using #idName -> #inlineRadio01
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()

#static dropdown
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_index(0)
time.sleep(2)
dropdown.select_by_visible_text("Female")
# dropdown.select_by_value()

# CSS Selectors -> tagname[attribute = 'value'] -> //input[@type='submit']
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Piyush Kaushal")

# there are 3 Xpaths which are same so we used the indexing as shown below
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("Binding")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
time.sleep(2)

# XPath -> //tagname[@attribute = 'value'] -> //input[@type='submit']
driver.find_element(By.XPATH, "//input[@type='submit']").click()

message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
assert "Success" in message

time.sleep(1)
driver.close()
