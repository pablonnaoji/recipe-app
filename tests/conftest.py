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
def another_recipe():
    return Recipe(
        name="Tomato Soup",
        ingredients=["4 tomatoes", "1 onion", "500ml stock", "salt", "pepper"],
        instructions=["Chop vegetables", "Simmer in stock for 20 minutes", "Blend until smooth"],
        servings=4,
    )


@pytest.fixture
def recipe_book(simple_recipe, another_recipe):
    book = RecipeBook()
    book.add(simple_recipe)
    book.add(another_recipe)
    return book


@pytest.fixture
def empty_book():
    return RecipeBook()
