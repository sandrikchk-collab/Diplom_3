import allure
import pytest

from data import Ingredients, Urls


@allure.feature('Основная функциональность')
class TestMainFunctionality:

    @allure.title('Клик по «Конструктор» открывает конструктор')
    def test_click_constructor_opens_constructor(self, main_page, feed_page):
        feed_page.open_feed()
        feed_page.go_to_constructor()

        assert main_page.is_constructor_opened()
        assert main_page.current_url() == Urls.MAIN

    @allure.title('Клик по «Лента заказов» открывает ленту заказов')
    def test_click_feed_opens_feed(self, main_page, feed_page):
        main_page.open_main()
        main_page.go_to_feed()

        assert feed_page.is_feed_opened()
        assert feed_page.current_url() == Urls.FEED

    @allure.title('Клик по ингредиенту открывает окно с его деталями')
    def test_click_ingredient_opens_modal(self, main_page):
        main_page.open_main()
        main_page.click_ingredient(Ingredients.BUN)

        assert main_page.is_ingredient_modal_opened()
        assert main_page.get_ingredient_modal_name() == Ingredients.BUN

    @allure.title('Окно с деталями ингредиента закрывается по крестику')
    def test_click_cross_closes_modal(self, main_page):
        main_page.open_main()
        main_page.click_ingredient(Ingredients.BUN)
        main_page.close_modal()

        assert main_page.is_ingredient_modal_closed()

    @allure.title('При добавлении ингредиента «{name}» его счётчик увеличивается на {increase}')
    @pytest.mark.parametrize('name, increase', [
        (Ingredients.BUN, 2),  # булка добавляется сразу сверху и снизу
        (Ingredients.SAUCE, 1),
    ], ids=['bun', 'sauce'])
    def test_add_ingredient_increases_counter(self, main_page, name, increase):
        main_page.open_main()
        before = main_page.get_ingredient_counter(name)
        main_page.add_ingredient(name)

        assert main_page.get_ingredient_counter(name) == before + increase
