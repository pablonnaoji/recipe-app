import pytest
from recipe import Recipe, RecipeBook


# ---------------------------------------------------------------------------
# Recipe – creation
# ---------------------------------------------------------------------------

class TestRecipeCreation:
    def test_stores_name(self, simple_recipe):
        assert simple_recipe.name == "Pasta"

    def test_stores_ingredients(self, simple_recipe):
        assert "200g pasta" in simple_recipe.ingredients

    def test_stores_instructions(self, simple_recipe):
        assert simple_recipe.instructions[0] == "Boil pasta"

    def test_stores_servings(self, simple_recipe):
        assert simple_recipe.servings == 2

    def test_default_servings_is_one(self):
        r = Recipe("Egg", ["1 egg"], ["Boil it"])
        assert r.servings == 1

    def test_strips_whitespace_from_name(self):
        r = Recipe("  Egg  ", ["1 egg"], ["Boil it"])
        assert r.name == "Egg"

    def test_strips_whitespace_from_ingredients(self):
        r = Recipe("Egg", ["  1 egg  "], ["Boil it"])
        assert r.ingredients == ["1 egg"]

    def test_strips_whitespace_from_instructions(self):
        r = Recipe("Egg", ["1 egg"], ["  Boil it  "])
        assert r.instructions == ["Boil it"]

    def test_raises_type_error_for_non_string_name(self):
        with pytest.raises(TypeError):
            Recipe(123, ["egg"], ["Boil"])

    def test_raises_value_error_for_empty_name(self):
        with pytest.raises(ValueError):
            Recipe("", ["egg"], ["Boil"])

    def test_raises_value_error_for_blank_name(self):
        with pytest.raises(ValueError):
            Recipe("   ", ["egg"], ["Boil"])

    def test_raises_value_error_for_none_name(self):
        with pytest.raises(ValueError):
            Recipe(None, ["egg"], ["Boil"])

    def test_raises_type_error_for_non_list_ingredients(self):
        with pytest.raises(TypeError):
            Recipe("Egg", "egg", ["Boil"])

    def test_raises_value_error_for_empty_ingredients_list(self):
        with pytest.raises(ValueError):
            Recipe("Egg", [], ["Boil"])

    def test_raises_type_error_for_non_string_ingredient(self):
        with pytest.raises(TypeError):
            Recipe("Egg", [1], ["Boil"])

    def test_raises_value_error_for_blank_ingredient(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["  "], ["Boil"])

    def test_raises_value_error_for_none_ingredient(self):
        with pytest.raises(ValueError):
            Recipe("Egg", [None], ["Boil"])

    def test_raises_value_error_for_none_ingredients(self):
        with pytest.raises(ValueError):
            Recipe("Egg", None, ["Boil"])

    def test_raises_type_error_for_non_list_instructions(self):
        with pytest.raises(TypeError):
            Recipe("Egg", ["egg"], "Boil")

    def test_raises_value_error_for_empty_instructions_list(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], [])

    def test_raises_type_error_for_non_string_instruction(self):
        with pytest.raises(TypeError):
            Recipe("Egg", ["egg"], [99])

    def test_raises_value_error_for_blank_instruction(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], ["  "])

    def test_raises_value_error_for_none_instruction(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], [None])

    def test_raises_value_error_for_none_instructions(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], None)

    def test_raises_value_error_for_zero_servings(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], ["Boil"], 0)

    def test_raises_value_error_for_negative_servings(self):
        with pytest.raises(ValueError):
            Recipe("Egg", ["egg"], ["Boil"], -1)

    def test_raises_type_error_for_string_servings(self):
        with pytest.raises(TypeError):
            Recipe("Egg", ["egg"], ["Boil"], "two")

    def test_raises_type_error_for_bool_servings(self):
        with pytest.raises(TypeError):
            Recipe("Egg", ["egg"], ["Boil"], True)

    def test_float_servings_that_is_whole_stored_as_int(self):
        r = Recipe("Egg", ["egg"], ["Boil"], 2.0)
        assert r.servings == 2
        assert isinstance(r.servings, int)


# ---------------------------------------------------------------------------
# Recipe – scale
# ---------------------------------------------------------------------------

class TestRecipeScale:
    def test_scale_doubles_servings(self, simple_recipe):
        scaled = simple_recipe.scale(2)
        assert scaled.servings == 4

    def test_scale_halves_servings(self, simple_recipe):
        scaled = simple_recipe.scale(0.5)
        assert scaled.servings == 1

    def test_scale_doubles_leading_numeric_amount(self):
        r = Recipe("Soup", ["2 cups water"], ["Boil"])
        scaled = r.scale(2)
        assert scaled.ingredients[0] == "4 cups water"

    def test_scale_halves_leading_numeric_amount(self):
        r = Recipe("Soup", ["4 cups water"], ["Boil"])
        scaled = r.scale(0.5)
        assert scaled.ingredients[0] == "2 cups water"

    def test_scale_leaves_non_numeric_ingredient_unchanged(self):
        r = Recipe("Salad", ["salt to taste"], ["Mix"])
        scaled = r.scale(3)
        assert scaled.ingredients[0] == "salt to taste"

    def test_scale_preserves_name(self, simple_recipe):
        scaled = simple_recipe.scale(2)
        assert scaled.name == simple_recipe.name

    def test_scale_preserves_instructions(self, simple_recipe):
        scaled = simple_recipe.scale(2)
        assert scaled.instructions == simple_recipe.instructions

    def test_scale_does_not_mutate_original(self, simple_recipe):
        original_servings = simple_recipe.servings
        simple_recipe.scale(3)
        assert simple_recipe.servings == original_servings

    def test_scale_by_one_returns_equivalent_recipe(self, simple_recipe):
        scaled = simple_recipe.scale(1)
        assert scaled.name == simple_recipe.name
        assert scaled.servings == simple_recipe.servings
        assert scaled.ingredients == simple_recipe.ingredients

    def test_scale_raises_for_zero_factor(self, simple_recipe):
        with pytest.raises(ValueError):
            simple_recipe.scale(0)

    def test_scale_raises_for_negative_factor(self, simple_recipe):
        with pytest.raises(ValueError):
            simple_recipe.scale(-1)

    def test_scale_raises_type_error_for_string_factor(self, simple_recipe):
        with pytest.raises(TypeError):
            simple_recipe.scale("2")

    def test_scale_raises_for_none_factor(self, simple_recipe):
        with pytest.raises(ValueError):
            simple_recipe.scale(None)

    def test_scale_raises_type_error_for_bool_factor(self, simple_recipe):
        with pytest.raises(TypeError):
            simple_recipe.scale(True)


# ---------------------------------------------------------------------------
# Recipe – serialization
# ---------------------------------------------------------------------------

class TestRecipeSerialization:
    def test_to_dict_contains_name(self, simple_recipe):
        assert simple_recipe.to_dict()["name"] == "Pasta"

    def test_to_dict_contains_ingredients(self, simple_recipe):
        assert simple_recipe.to_dict()["ingredients"] == simple_recipe.ingredients

    def test_to_dict_contains_instructions(self, simple_recipe):
        assert simple_recipe.to_dict()["instructions"] == simple_recipe.instructions

    def test_to_dict_contains_servings(self, simple_recipe):
        assert simple_recipe.to_dict()["servings"] == 2

    def test_to_dict_ingredients_is_a_copy(self, simple_recipe):
        d = simple_recipe.to_dict()
        d["ingredients"].append("extra")
        assert "extra" not in simple_recipe.ingredients

    def test_from_dict_roundtrip_name(self, simple_recipe):
        assert Recipe.from_dict(simple_recipe.to_dict()).name == simple_recipe.name

    def test_from_dict_roundtrip_ingredients(self, simple_recipe):
        assert Recipe.from_dict(simple_recipe.to_dict()).ingredients == simple_recipe.ingredients

    def test_from_dict_roundtrip_instructions(self, simple_recipe):
        assert Recipe.from_dict(simple_recipe.to_dict()).instructions == simple_recipe.instructions

    def test_from_dict_roundtrip_servings(self, simple_recipe):
        assert Recipe.from_dict(simple_recipe.to_dict()).servings == simple_recipe.servings

    def test_from_dict_defaults_servings_to_one(self):
        r = Recipe.from_dict({"name": "Egg", "ingredients": ["1 egg"], "instructions": ["Boil"]})
        assert r.servings == 1

    def test_from_dict_raises_on_none(self):
        with pytest.raises(ValueError):
            Recipe.from_dict(None)

    def test_from_dict_raises_on_non_dict(self):
        with pytest.raises(TypeError):
            Recipe.from_dict("not a dict")

    def test_from_dict_raises_on_missing_name(self):
        with pytest.raises(KeyError):
            Recipe.from_dict({"ingredients": ["egg"], "instructions": ["Boil"]})

    def test_from_dict_raises_on_missing_ingredients(self):
        with pytest.raises(KeyError):
            Recipe.from_dict({"name": "Egg", "instructions": ["Boil"]})

    def test_from_dict_raises_on_missing_instructions(self):
        with pytest.raises(KeyError):
            Recipe.from_dict({"name": "Egg", "ingredients": ["egg"]})


# ---------------------------------------------------------------------------
# Recipe – repr
# ---------------------------------------------------------------------------

class TestRecipeRepr:
    def test_repr_contains_name(self, simple_recipe):
        assert "Pasta" in repr(simple_recipe)

    def test_repr_singular_serving(self):
        r = Recipe("Egg", ["1 egg"], ["Boil"])
        assert "1 serving" in repr(r)

    def test_repr_plural_servings(self, simple_recipe):
        assert "2 servings" in repr(simple_recipe)


# ---------------------------------------------------------------------------
# RecipeBook – add
# ---------------------------------------------------------------------------

class TestRecipeBookAdd:
    def test_add_increases_length(self, empty_book, simple_recipe):
        empty_book.add(simple_recipe)
        assert len(empty_book) == 1

    def test_add_duplicate_raises(self, recipe_book, simple_recipe):
        with pytest.raises(ValueError):
            recipe_book.add(simple_recipe)

    def test_add_none_raises(self, empty_book):
        with pytest.raises(ValueError):
            empty_book.add(None)

    def test_add_non_recipe_raises(self, empty_book):
        with pytest.raises(TypeError):
            empty_book.add("not a recipe")


# ---------------------------------------------------------------------------
# RecipeBook – get
# ---------------------------------------------------------------------------

class TestRecipeBookGet:
    def test_get_returns_correct_recipe(self, recipe_book, simple_recipe):
        assert recipe_book.get("Pasta") is simple_recipe

    def test_get_missing_raises_key_error(self, recipe_book):
        with pytest.raises(KeyError):
            recipe_book.get("Nonexistent")

    def test_get_none_raises_key_error(self, recipe_book):
        with pytest.raises(KeyError):
            recipe_book.get(None)

    def test_get_non_string_raises_type_error(self, recipe_book):
        with pytest.raises(TypeError):
            recipe_book.get(42)


# ---------------------------------------------------------------------------
# RecipeBook – remove
# ---------------------------------------------------------------------------

class TestRecipeBookRemove:
    def test_remove_decreases_length(self, recipe_book):
        recipe_book.remove("Pasta")
        assert len(recipe_book) == 1

    def test_remove_makes_recipe_unreachable(self, recipe_book):
        recipe_book.remove("Pasta")
        with pytest.raises(KeyError):
            recipe_book.get("Pasta")

    def test_remove_missing_raises_key_error(self, empty_book):
        with pytest.raises(KeyError):
            empty_book.remove("Ghost")

    def test_remove_none_raises_key_error(self, recipe_book):
        with pytest.raises(KeyError):
            recipe_book.remove(None)


# ---------------------------------------------------------------------------
# RecipeBook – list_names
# ---------------------------------------------------------------------------

class TestRecipeBookListNames:
    def test_list_names_returns_all_names(self, recipe_book):
        names = recipe_book.list_names()
        assert "Pasta" in names
        assert "Tomato Soup" in names

    def test_list_names_is_sorted(self, recipe_book):
        names = recipe_book.list_names()
        assert names == sorted(names)

    def test_list_names_empty_book(self, empty_book):
        assert empty_book.list_names() == []


# ---------------------------------------------------------------------------
# RecipeBook – search
# ---------------------------------------------------------------------------

class TestRecipeBookSearch:
    def test_search_matches_by_recipe_name(self, recipe_book):
        results = recipe_book.search("Pasta")
        assert len(results) == 1
        assert results[0].name == "Pasta"

    def test_search_matches_by_ingredient(self, recipe_book):
        results = recipe_book.search("garlic")
        assert any(r.name == "Pasta" for r in results)

    def test_search_matches_by_instruction_keyword(self, recipe_book):
        results = recipe_book.search("Blend")
        assert any(r.name == "Tomato Soup" for r in results)

    def test_search_is_case_insensitive(self, recipe_book):
        assert recipe_book.search("PASTA") == recipe_book.search("pasta")

    def test_search_returns_empty_list_for_no_match(self, recipe_book):
        assert recipe_book.search("xylophone") == []

    def test_search_raises_for_blank_keyword(self, recipe_book):
        with pytest.raises(ValueError):
            recipe_book.search("   ")

    def test_search_raises_for_none_keyword(self, recipe_book):
        with pytest.raises(ValueError):
            recipe_book.search(None)

    def test_search_raises_type_error_for_non_string(self, recipe_book):
        with pytest.raises(TypeError):
            recipe_book.search(123)


# ---------------------------------------------------------------------------
# RecipeBook – len
# ---------------------------------------------------------------------------

class TestRecipeBookLen:
    def test_len_empty(self, empty_book):
        assert len(empty_book) == 0

    def test_len_after_adds(self, empty_book, simple_recipe, another_recipe):
        empty_book.add(simple_recipe)
        assert len(empty_book) == 1
        empty_book.add(another_recipe)
        assert len(empty_book) == 2
