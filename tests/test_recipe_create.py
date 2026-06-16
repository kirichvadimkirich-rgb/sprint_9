import pytest
import allure
from config.settings import BASE_URL
from config.endpoints import MAIN_PAGE_URL
from pages.main_page import MainPage
from pages.recipe_create_page import RecipeCreatePage
from data.generator import generate_recipe_data


@allure.feature("Создание рецепта")
@allure.link(BASE_URL, name='Ссылка на сайт')
class TestRecipeCreate:

    @allure.title("Создание рецепта авторизованным пользователем")
    @allure.description("Проверяем, что пользователь может создать рецепт, выбрав ингредиент из выпадающего списка, и карточка рецепта отображается с корректным названием")
    def test_create_recipe_success(self, browser, logged_in_user):
        logged_in_user
        recipe_data = generate_recipe_data()

        with allure.step("Нажать кнопку 'Создать рецепт' на главной странице"):
            main_page = MainPage(browser)
            main_page.click_create_recipe_button()

        with allure.step(f"Заполнить форму создания рецепта: название '{recipe_data['name']}', ингредиенты, шаги, время"):
            recipe_page = RecipeCreatePage(browser)
            recipe_page.create_recipe(recipe_data)
            
        with allure.step("Ожидать перехода на страницу созданного рецепта (URL содержит '/recipes/')"):
            # Ждём, что после создания рецепта мы попали на страницу рецепта
            recipe_page._wait_for_url(MAIN_PAGE_URL)

        with allure.step("Проверить, что карточка созданного рецепта отображается"):
            assert recipe_page.is_recipe_card_displayed(), "Карточка рецепта не появилась"

        with allure.step(f"Проверить, что название рецепта соответствует '{recipe_data['name']}'"):
            actual_title = recipe_page.get_recipe_title_from_card()
            assert actual_title == recipe_data["name"], \
                f"Ожидалось '{recipe_data['name']}', получено '{actual_title}'"

        