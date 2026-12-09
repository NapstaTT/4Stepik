import math
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Firefox()

try:
    browser.get("http://suninjuly.github.io/explicit_wait2.html")

    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    browser.find_element(By.ID, "book").click()

    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.ID, "answer"))
    )

    x = int(browser.find_element(By.ID, "input_value").text)
    result = str(math.log(abs(12 * math.sin(x))))

    browser.find_element(By.ID, "answer").send_keys(result)
    browser.find_element(By.ID, "solve").click()

    WebDriverWait(browser, 10).until(EC.alert_is_present())
    print("Ответ:", browser.switch_to.alert.text)
    browser.switch_to.alert.accept()

finally:
    browser.quit()