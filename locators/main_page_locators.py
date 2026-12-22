from selenium.webdriver.common.by import By


class MainPageLocators:
    TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # Заголовок «Соберите бургер»
    BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")  # Корзина, куда перетаскивают ингредиенты
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка «Оформить заказ»

    # Окно с деталями ингредиента
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')][.//h2[text()='Детали ингредиента']]")  # Открытое окно «Детали ингредиента»
    INGREDIENT_MODAL_NAME = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//p[contains(@class, 'text_type_main-medium')]")  # Название ингредиента в окне

    # Окно с номером заказа
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')][.//p[text()='идентификатор заказа']]")  # Открытое окно с номером заказа
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'Modal_modal__title')]")  # Номер заказа

    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")  # Крестик в открытом окне

    @staticmethod
    def ingredient(name):
        return By.XPATH, f"//a[contains(@class, 'BurgerIngredient_ingredient')][.//p[text()='{name}']]"  # Карточка ингредиента

    @staticmethod
    def ingredient_counter(name):
        return By.XPATH, f"//a[.//p[text()='{name}']]//p[contains(@class, 'counter_counter__num')]"  # Счётчик на карточке ингредиента
