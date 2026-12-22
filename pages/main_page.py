import allure

from data import Ingredients, Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    ORDER_NUMBER_PLACEHOLDER = "9999"  # показывается, пока сервер не вернул настоящий номер

    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(Urls.MAIN)

    @allure.step("Проверить, что открыт «Конструктор»")
    def is_constructor_opened(self):
        return self.is_visible(MainPageLocators.TITLE)

    @allure.step("Кликнуть по ингредиенту «{name}»")
    def click_ingredient(self, name):
        self.click(MainPageLocators.ingredient(name))

    @allure.step("Проверить, что окно с деталями ингредиента открыто")
    def is_ingredient_modal_opened(self):
        return self.is_visible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Проверить, что окно с деталями ингредиента закрыто")
    def is_ingredient_modal_closed(self):
        return self.is_not_visible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Получить название ингредиента в окне")
    def get_ingredient_modal_name(self):
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_NAME)

    @allure.step("Закрыть окно по крестику")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Добавить в заказ ингредиент «{name}»")
    def add_ingredient(self, name):
        self.drag_and_drop(MainPageLocators.ingredient(name), MainPageLocators.BASKET)

    @allure.step("Получить счётчик ингредиента «{name}»")
    def get_ingredient_counter(self, name):
        return int(self.get_text(MainPageLocators.ingredient_counter(name)))

    @allure.step("Оформить заказ и получить его номер")
    def create_order(self):
        self.add_ingredient(Ingredients.BUN)
        self.add_ingredient(Ingredients.SAUCE)
        self.click(MainPageLocators.ORDER_BUTTON)
        self.find(MainPageLocators.ORDER_MODAL)
        number = self.wait_text_changed(MainPageLocators.ORDER_NUMBER, self.ORDER_NUMBER_PLACEHOLDER)
        self.close_modal()
        return number
