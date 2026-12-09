
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = None

try:
    browser = webdriver.Firefox()
    browser.get("http://suninjuly.github.io/find_xpath_form")

    # Заполняем форму
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")

    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")

    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")

    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")

    # Ищем нужную кнопку через XPath
    button = browser.find_element(
        By.XPATH, "//button[text()='Submit']"
    )
    button.click()

    time.sleep(30)

finally:
    if browser is not None:
        browser.quit()
