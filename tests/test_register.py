import allure
from config.settings import BASE_URL
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from data.generator import generate_user_data


@allure.feature("Создание аккаунта")
@allure.link(BASE_URL, name='Ссылка на сайт')
class TestRegister:

    @allure.title("Создание аккаунта и переход на страницу авторизации")
    @allure.description("Проверяем, что после регистрации пользователь перенаправляется на страницу входа и видит форму авторизации")
    def test_register_and_redirect_to_login(self, browser):
        user_data = generate_user_data()
        login_page = LoginPage(browser) 
        login_page.go_to_create_account()

        register_page = RegisterPage(browser)
        register_page.register(user_data)

        login_page = LoginPage(browser)
        login_page._wait_for_url("signin")
    
        with allure.step("Проверить, что произошёл переход на страницу авторизации (URL содержит 'signin')"):
            assert "signin" in browser.current_url

        with allure.step("Проверить, что форма авторизации отображается на странице"):
            assert login_page.is_login_form_displayed(), "Форма авторизации не найдена"
