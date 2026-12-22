import allure

from data import Urls
from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step("Войти в аккаунт")
    def login(self, email, password):
        self.open(Urls.LOGIN)
        self.type(LoginPageLocators.EMAIL_INPUT, email)
        self.type(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
        self.find(MainPageLocators.ORDER_BUTTON)  # кнопка появляется только после входа
