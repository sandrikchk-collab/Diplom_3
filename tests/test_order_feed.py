import allure
import pytest


@allure.feature('Раздел «Лента заказов»')
@pytest.mark.usefixtures('logged_in')
class TestOrderFeed:

    @allure.title('Новый заказ увеличивает счётчик «Выполнено за всё время»')
    def test_new_order_increases_total_counter(self, main_page, feed_page):
        main_page.go_to_feed()
        before = feed_page.get_total_counter()
        feed_page.go_to_constructor()
        main_page.create_order()
        main_page.go_to_feed()

        assert feed_page.get_total_counter() > before

    @allure.title('Новый заказ увеличивает счётчик «Выполнено за сегодня»')
    def test_new_order_increases_today_counter(self, main_page, feed_page):
        main_page.go_to_feed()
        before = feed_page.get_today_counter()
        feed_page.go_to_constructor()
        main_page.create_order()
        main_page.go_to_feed()

        assert feed_page.get_today_counter() > before

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_new_order_appears_in_progress(self, main_page, feed_page):
        number = main_page.create_order()
        main_page.go_to_feed()

        assert feed_page.is_order_in_progress(number)
