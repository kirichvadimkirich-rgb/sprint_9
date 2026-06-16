import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import BASE_URL, SELENOID_URL
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from data.generator import generate_user_data


def get_driver():
    if SELENOID_URL:
        options = Options()
        options.set_capability("browserName", "chrome")
        options.set_capability("browserVersion", "latest")
        options.set_capability("selenoid:options", {"enableVideo": False})
        options.set_capability("acceptInsecureCerts", True)
        return webdriver.Remote(command_executor=SELENOID_URL, options=options)
    else:
        options = Options()
        options.add_argument("--window-size=1920,1080")
        return webdriver.Chrome(options=options)


@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.fixture
def browser(driver):
    driver.get(BASE_URL)
    return driver


@pytest.fixture
def registered_user(browser):
    user_data = generate_user_data()
    login_page = LoginPage(browser) 
    login_page.go_to_create_account()
    register_page = RegisterPage(browser)
    register_page.register(user_data)
    login_page = LoginPage(browser)
    login_page._wait_for_url("signin")
    return user_data


@pytest.fixture
def logged_in_user(browser, registered_user):
    login_page = LoginPage(browser)
    login_page.login(registered_user["username"], registered_user["password"])
    main_page = MainPage(browser)
    main_page.wait_for_success_login()
    return registered_user