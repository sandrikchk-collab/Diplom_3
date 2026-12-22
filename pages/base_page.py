import allure
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import WAIT_TIMEOUT
from locators.header_locators import HeaderLocators

# ActionChains.drag_and_drop не работает с HTML5 drag and drop в Firefox, поэтому события отправляются через JS
DRAG_AND_DROP_SCRIPT = """
const [source, target] = arguments;
const dataTransfer = new DataTransfer();
const fire = (element, type) => element.dispatchEvent(
    new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer})
);
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        # клик может попасть в окно загрузки или в перерисованный элемент — тогда ждём и повторяем
        self.wait = WebDriverWait(
            driver, WAIT_TIMEOUT,
            ignored_exceptions=[ElementClickInterceptedException, StaleElementReferenceException],
        )

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Найти видимый элемент {locator}")
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Кликнуть по элементу {locator}")
    def click(self, locator):
        self.wait.until(lambda driver: self._click_if_ready(locator))

    def _click_if_ready(self, locator):
        element = EC.element_to_be_clickable(locator)(self.driver)
        if not element:
            return False
        element.click()
        return True

    @allure.step("Ввести текст в поле {locator}")
    def type(self, locator, text):
        self.find(locator).send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.find(locator).text

    @allure.step("Дождаться, что текст элемента {locator} станет не «{text}»")
    def wait_text_changed(self, locator, text):
        self.wait.until(lambda driver: driver.find_element(*locator).text not in ("", text))
        return self.get_text(locator)

    @allure.step("Проверить, что элемент {locator} отображается")
    def is_visible(self, locator):
        try:
            return self.find(locator).is_displayed()
        except TimeoutException:
            return False

    @allure.step("Проверить, что элемент {locator} исчез")
    def is_not_visible(self, locator):
        try:
            return bool(self.wait.until(EC.invisibility_of_element_located(locator)))
        except TimeoutException:
            return False

    @allure.step("Перетащить элемент {source} на {target}")
    def drag_and_drop(self, source, target):
        self.driver.execute_script(DRAG_AND_DROP_SCRIPT, self.find(source), self.find(target))

    @allure.step("Получить текущий URL")
    def current_url(self):
        return self.driver.current_url

    @allure.step("Перейти в «Конструктор» через шапку")
    def go_to_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Перейти в «Ленту заказов» через шапку")
    def go_to_feed(self):
        self.click(HeaderLocators.FEED_LINK)
