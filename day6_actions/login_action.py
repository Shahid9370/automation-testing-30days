from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/login")

# Perform actions
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.NAME, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

print("Login attempted")

driver.quit()