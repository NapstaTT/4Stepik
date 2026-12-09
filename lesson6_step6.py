
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = None

try:
    browser = webdriver.Firefox()
    browser.get("http://suninjuly.github.io/huge_form.html")

    elements = browser.find_elements(By.TAG_NAME, "input")

    for element in elements:
        element.send_keys("test")

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    time.sleep(30)

finally:
    if browser is not None:
        browser.quit()
