import allure

from data import Urls
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):

    @allure.step("Открыть «Ленту заказов»")
    def open_feed(self):
        self.open(Urls.FEED)

    @allure.step("Проверить, что открыта «Лента заказов»")
    def is_feed_opened(self):
        return self.is_visible(FeedPageLocators.TITLE)

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_counter(self):
        return int(self.get_text(FeedPageLocators.TOTAL_COUNTER))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_counter(self):
        return int(self.get_text(FeedPageLocators.TODAY_COUNTER))

    @allure.step("Проверить, что заказ {number} есть в разделе «В работе»")
    def is_order_in_progress(self, number):
        return self.is_visible(FeedPageLocators.order_in_progress(number.zfill(5)))  # в ленте номер дополнен нулями
