from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_FIELD = (By.NAME, "email")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGIN_FORM = (By.CSS_SELECTOR, "form")

    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//a[text()='Создать аккаунт']")