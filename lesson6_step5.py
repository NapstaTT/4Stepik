
import math
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


link = "http://suninjuly.github.io/find_link_text"

browser = None

try:
    browser = webdriver.Firefox()
    browser.get(link)

    link_text = str(math.ceil(math.pow(math.pi, math.e) * 10000))

    link_element = browser.find_element(By.LINK_TEXT, link_text)
    link_element.click()

    WebDriverWait(browser, 10).until(
        EC.url_contains("find_link_text_redirect13")
    )

    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "input"))
    )

    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")

    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")

    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")

    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    time.sleep(3)

finally:
    if browser is not None:
        browser.quit()
