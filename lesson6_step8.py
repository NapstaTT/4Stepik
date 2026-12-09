
from selenium import webdriver
from selenium.webdriver.common.by import By


link = "http://suninjuly.github.io/registration2.html"
browser = None

try:
    browser = webdriver.Firefox()
    browser.get(link)

    # Имя
    first_name = browser.find_element(
        By.CSS_SELECTOR, "div.first_block input.first"
    )
    first_name.send_keys("Ivan")

    # Фамилия
    last_name = browser.find_element(
        By.CSS_SELECTOR, "div.first_block input.second"
    )
    last_name.send_keys("Petrov")

    # Электронная почта
    email = browser.find_element(
        By.CSS_SELECTOR, "div.first_block input.third"
    )
    email.send_keys("ivan.petrov@example.com")

    # Отправка формы
    button = browser.find_element(
        By.CSS_SELECTOR, "button.btn"
    )
    button.click()

finally:
    if browser is not None:
        browser.quit()
