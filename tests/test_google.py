from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time


service = Service("C:/Users/syeda/Desktop/selenium qa project/chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")

search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium testing")

time.sleep(3)
driver.quit()