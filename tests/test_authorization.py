import allure
from config.settings import BASE_URL
from config.endpoints import MAIN_PAGE_URL
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.feature("Авторизация")
@allure.link(BASE_URL, name='Ссылка на сайт')
class TestAuthorization:

    @allure.title("Успешная авторизация с валидными данными")
    @allure.description("Проверяем, что после входа пользователь попадает на главную страницу и видит кнопку 'Выход'")
    def test_login_success(self, browser, registered_user):
        with allure.step(f"Ввести username {registered_user['username']} и пароль, нажать 'Войти'"):
            login_page = LoginPage(browser)
            login_page.login(registered_user["username"], registered_user["password"])
            
        main_page = MainPage(browser)

        with allure.step("Ожидать редиректа на главную страницу"):
            main_page.wait_for_success_login()

        with allure.step("Проверить, что открыта главная страница (лента рецептов)"):
            assert MAIN_PAGE_URL in browser.current_url

        with allure.step("Проверить, что кнопка 'Выход' отображается"):
            assert main_page.is_logout_button_displayed(), "Кнопка 'Выход' не найдена"
