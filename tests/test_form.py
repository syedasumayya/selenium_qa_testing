from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

service = Service("C:/Users/syeda/Desktop/selenium qa project/chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.saucedemo.com")


driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()


time.sleep(3)
assert "Products" in driver.page_source

driver.quit()