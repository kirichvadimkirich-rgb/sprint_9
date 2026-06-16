import allure
from pages.base_page import BasePage
from locators.register_page_locators import RegisterPageLocators


class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RegisterPageLocators()

    @allure.step("Зарегистрировать нового пользователя")
    def register(self, user_data):
        self._send_keys(self.locators.FIRST_NAME_FIELD, user_data["first_name"])
        self._send_keys(self.locators.LAST_NAME_FIELD, user_data["last_name"])
        self._send_keys(self.locators.USERNAME_FIELD, user_data["username"])
        self._send_keys(self.locators.EMAIL_FIELD, user_data["email"])
        self._send_keys(self.locators.PASSWORD_FIELD, user_data["password"])
        self.go_to_create_account()

    @allure.step("Нажать кнопку 'Создать аккаунт'.")
    def go_to_create_account(self):
        self._click(self.locators.CREATE_ACCOUNT_BUTTON)    