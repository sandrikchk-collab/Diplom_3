from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")  # Поле «Email»
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")  # Поле «Пароль»
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка «Войти»
