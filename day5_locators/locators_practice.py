from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/login")

# Find elements
username = driver.find_element(By.ID, "username")
password = driver.find_element(By.NAME, "password")
login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")

print("Elements found successfully")

driver.quit()