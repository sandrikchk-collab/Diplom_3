from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//header//a[.//p[text()='Конструктор']]")  # Ссылка «Конструктор»
    FEED_LINK = (By.XPATH, "//header//a[.//p[text()='Лента Заказов']]")  # Ссылка «Лента Заказов»
