from selenium.webdriver.common.by import By


class RecipeCreatePageLocators:
    RECIPE_NAME_FIELD = (By.XPATH, "//label[.//div[text()='Название рецепта']]/input")
    INGREDIENTS_FIELD = (By.XPATH, "//label[.//div[text()='Ингредиенты']]/input")
    INGREDIENTS_DROPDOWN_LIST = (By.XPATH, "//*[contains(text(), '{}')]")
    INGREDIENTS_AMOUNT_FIELD = (By.XPATH, "//div[contains(@class, 'styles_ingredientsAmountInput')]//input")
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//div[text()='Добавить ингредиент']")
    COOKING_TIME_FIELD = (By.XPATH, "//label[.//div[text()='Время приготовления']]/input")
    RECIPE_DESCRIPTION_FIELD = (By.XPATH, "//label[.//div[text()='Описание рецепта']]/textarea")
    IMAGE_INPUT = (By.XPATH, "//input[@type='file']")
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Создать рецепт']")


    
    RECIPE_CARD = (By.XPATH,  "//div[contains(@class, 'style_container')]/div[contains(@class, 'styles_single-card')]")
    RECIPE_TITLE_ON_CARD = (By.XPATH, "//h1[contains(@class, 'styles_single-card__title')]")
   