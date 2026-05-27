import pytest
from recipe import Recipe, RecipeBook


@pytest.fixture
def simple_recipe():
    return Recipe(
        name="Pasta",
        ingredients=["200g pasta", "2 cloves garlic", "olive oil", "salt"],
        instructions=["Boil pasta", "Sauté garlic in oil", "Combine and serve"],
        servings=2,
    )


@pytest.fixture
def recipe_book():
    return RecipeBook()
