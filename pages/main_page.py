import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from config.endpoints import MAIN_PAGE_URL


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()

    @allure.step("Проверить, что кнопка 'Выход' отображается")
    def is_logout_button_displayed(self):
        return self._is_displayed(self.locators.LOGOUT_BUTTON)

    @allure.step("Нажать кнопку 'Создать рецепт'")
    def click_create_recipe_button(self):
        self._click(self.locators.CREATE_RECIPE_BUTTON)


    @allure.step("Ожидать успешного входа (редирект на главную)")
    def wait_for_success_login(self):
        self._wait_for_url(MAIN_PAGE_URL)    