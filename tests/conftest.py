import pytest
from selenium import webdriver

from data import BROWSERS
from helpers import create_user, delete_user
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


def pytest_addoption(parser):
    parser.addoption('--headless', action='store_true', help='запустить браузеры без окна')


def create_driver(browser, headless):
    if browser == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument('--window-size=1920,1080')
        if headless:
            options.add_argument('--headless=new')
        return webdriver.Chrome(options=options)
    options = webdriver.FirefoxOptions()
    options.add_argument('--width=1920')
    options.add_argument('--height=1080')
    if headless:
        options.add_argument('--headless')
    return webdriver.Firefox(options=options)


@pytest.fixture(params=BROWSERS)
def driver(request):
    """Браузер: каждый тест запускается в Chrome и в Firefox."""
    browser = create_driver(request.param, request.config.getoption('--headless'))
    yield browser
    browser.quit()


@pytest.fixture
def user():
    """Пользователь, созданный через API. После теста удаляется."""
    new_user = create_user()
    yield new_user
    delete_user(new_user['access_token'])


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)


@pytest.fixture
def logged_in(driver, user):
    """Вход в аккаунт: без него нельзя оформить заказ."""
    LoginPage(driver).login(user['email'], user['password'])
