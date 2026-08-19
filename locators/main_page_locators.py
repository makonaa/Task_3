from selenium.webdriver.common.by import By

class MainPageLocators:
    MAIN_PAGE_LOADER_LOCATOR = (By.CSS_SELECTOR, 'img[alt="loading animation"]')
    ACCOUNT_BUTTON_LOCATOR = (By.XPATH, '//p[text()="Личный Кабинет"]')
    INGREDIENT_DETAILS_HEADER_LOCATOR = (By.XPATH, '//h2[text()="Детали ингредиента"]')
    INGREDIENT_X_BUTTON_LOCATOR = (By.XPATH, '//h2[text()="Детали ингредиента"]/../../button')
    ORDER_LOCATOR = (By.CSS_SELECTOR, 'section[class*="BurgerConstructor_basket"')
    CREATE_ORDER_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Оформить заказ"]')
    ORDER_CONFIRMATION_POPUP_TEXT_LOCATOR = (By.XPATH, '//p[text()="Ваш заказ начали готовить"]')
    ORDER_NUMBER_LOCATOR = (By.XPATH, '//p[text()="идентификатор заказа"]/../h2')
    CONFIRMATION_POPUP_X_BUTTON_LOCATOR = (By.XPATH, '// p[text() = "идентификатор заказа"] /../../ button')
    ORDER_FEED_LOCATOR = (By.CSS_SELECTOR, 'a[href="/feed"]')

class IngredientLocators:
    BUNS_LOCATORS = [
        (By.XPATH, '//img[@alt="Краторная булка N-200i"]'),
        (By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]')
    ]

    SAUCES_LOCATORS = [
        (By.XPATH, '//img[@alt="Соус с шипами Антарианского плоскоходца"]'),
        (By.XPATH, '//img[@alt="Соус Spicy-X"]'),
        (By.XPATH, '//img[@alt="Соус фирменный Space Sauce"]'),
        (By.XPATH, '//img[@alt="Соус традиционный галактический"]')
    ]
    FILLINGS_LOCATORS = [
        (By.XPATH, '//img[@alt="Хрустящие минеральные кольца"]'),
        (By.XPATH, '//img[@alt="Плоды Фалленианского дерева"]'),
        (By.XPATH, '//img[@alt="Кристаллы марсианских альфа-сахаридов"]'),
        (By.XPATH, '//img[@alt="Мини-салат Экзо-Плантаго"]'),
        (By.XPATH, '//img[@alt="Сыр с астероидной плесенью"]'),
        (By.XPATH, '//img[@alt="Филе Люминесцентного тетраодонтимформа"]'),
        (By.XPATH, '//img[@alt="Мясо бессмертных моллюсков Protostomia"]'),
        (By.XPATH, '//img[@alt="Говяжий метеорит (отбивная)"]'),
        (By.XPATH, '//img[@alt="Биокотлета из марсианской Магнолии"]')
    ]
    ALL_INGREDIENT_LOCATORS = BUNS_LOCATORS + SAUCES_LOCATORS + FILLINGS_LOCATORS

    @staticmethod
    def get_counter_locator(locator):
        counter_locator = (By.XPATH, f'{locator[1]}/..//p[@class="counter_counter__num__3nue1"]')
        return counter_locator
