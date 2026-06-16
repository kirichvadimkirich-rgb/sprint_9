import allure
from pages.base_page import BasePage
from locators.recipe_create_page_locators import RecipeCreatePageLocators
import os
from pathlib import Path
from data.test_data import TEST_IMAGE_PATH

class RecipeCreatePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = RecipeCreatePageLocators()

    @allure.step("Заполнить форму создания рецепта")
    def create_recipe(self, recipe_data):
        self._send_keys(self.locators.RECIPE_NAME_FIELD, recipe_data["name"])
        self._add_ingredient(recipe_data["ingredients"])
        self._send_keys(self.locators.INGREDIENTS_AMOUNT_FIELD, recipe_data["ingredients_amount"])
        self._click(self.locators.ADD_INGREDIENT_BUTTON)
        self._send_keys(self.locators.COOKING_TIME_FIELD, str(recipe_data["cooking_time"]))
        self._send_keys(self.locators.RECIPE_DESCRIPTION_FIELD, recipe_data["recipe_description"])
        self.upload_image(self.locators.IMAGE_INPUT, TEST_IMAGE_PATH)
        self._click(self.locators.SUBMIT_BUTTON)

    @allure.step("Добавить ингредиент из выпадающего списка")
    def _add_ingredient(self, ingredient_name):
        self._send_keys(self.locators.INGREDIENTS_FIELD, ingredient_name)
         # Формируем локатор для элемента с нужным текстом
        suggestion_locator = self._format_locator(self.locators.INGREDIENTS_DROPDOWN_LIST, ingredient_name)
        self._click(suggestion_locator)
        
    @allure.step("Проверить, что карточка рецепта отображается")
    def is_recipe_card_displayed(self):
        return self._is_displayed(self.locators.RECIPE_CARD)

    @allure.step("Получить название рецепта из карточки")
    def get_recipe_title_from_card(self):
        return self._get_text(self.locators.RECIPE_TITLE_ON_CARD)
    
    @allure.step("Загрузить изображение рецепта")
    def upload_image(self, locator, image_path):
        # Преобразуем в абсолютный путь, если передан относительный
        if not os.path.isabs(image_path):
            image_path = str(Path(image_path).absolute())
        # Проверяем, существует ли файл
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Файл изображения не найден: {image_path}")
        # Находим элемент input[type="file"] и отправляем путь
        element = self._wait_for_presence(locator) 
        element.send_keys(image_path)