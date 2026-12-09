import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Firefox()

try:
    browser.get("http://suninjuly.github.io/file_input.html")

    browser.find_element(By.NAME, "firstname").send_keys("Ivan")
    browser.find_element(By.NAME, "lastname").send_keys("Petrov")
    browser.find_element(By.NAME, "email").send_keys("test@example.com")

    file_path = os.path.abspath("upload_file.txt")
    with open(file_path, "w") as f:
        pass

    browser.find_element(By.ID, "file").send_keys(file_path)

    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    WebDriverWait(browser, 10).until(EC.alert_is_present())
    alert = browser.switch_to.alert
    print("Ответ:", alert.text)
    alert.accept()

finally:
    time.sleep(3)
    if os.path.exists("upload_file.txt"):
        os.remove("upload_file.txt")
    browser.quit()