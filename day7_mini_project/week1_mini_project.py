from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

sites = {
    "Google": ("https://www.google.com", "Google"),
    "GitHub": ("https://github.com", "GitHub"),
    "StackOverflow": ("https://stackoverflow.com", "Stack Overflow")
}

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

for name, (url, expected_title) in sites.items():
    try:
        driver.get(url)
        actual_title = driver.title
        
        if expected_title in actual_title:
            print(name, "PASS")
        else:
            print(name, "FAIL")
    except Exception as e:
        print(name, "ERROR", e)

driver.quit()