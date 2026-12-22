from selenium.webdriver.common.by import By


class FeedPageLocators:
    TITLE = (By.XPATH, "//h1[text()='Лента заказов']")  # Заголовок «Лента заказов»
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")  # Счётчик «Выполнено за все время»
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")  # Счётчик «Выполнено за сегодня»

    @staticmethod
    def order_in_progress(number):
        return By.XPATH, f"//ul[contains(@class, 'OrderFeed_orderListReady')]/li[.='{number}']"  # Номер заказа в разделе «В работе»
