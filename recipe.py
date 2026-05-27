class Recipe:
    def __init__(self, name: str, ingredients: list[str], instructions: list[str], servings: int = 1):
        if name is not None:
            if isinstance(name, str):
                if len(name.strip()) > 0:
                    if len(name.strip()) <= 200:
                        self.name = name.strip()
                    else:
                        raise ValueError("Name exceeds 200 characters")
                else:
                    raise ValueError("Name cannot be empty")
            else:
                raise TypeError("Name must be a string")
        else:
            raise ValueError("Name cannot be None")

        if ingredients is not None:
            if isinstance(ingredients, list):
                if len(ingredients) > 0:
                    validated = []
                    for item in ingredients:
                        if item is not None:
                            if isinstance(item, str):
                                if len(item.strip()) > 0:
                                    validated.append(item.strip())
                                else:
                                    raise ValueError("Ingredient cannot be blank")
                            else:
                                raise TypeError("Each ingredient must be a string")
                        else:
                            raise ValueError("Ingredient cannot be None")
                    self.ingredients = validated
                else:
                    raise ValueError("Ingredients list cannot be empty")
            else:
                raise TypeError("Ingredients must be a list")
        else:
            raise ValueError("Ingredients cannot be None")

        if instructions is not None:
            if isinstance(instructions, list):
                if len(instructions) > 0:
                    validated_steps = []
                    for step in instructions:
                        if step is not None:
                            if isinstance(step, str):
                                if len(step.strip()) > 0:
                                    validated_steps.append(step.strip())
                                else:
                                    raise ValueError("Instruction step cannot be blank")
                            else:
                                raise TypeError("Each instruction must be a string")
                        else:
                            raise ValueError("Instruction cannot be None")
                    self.instructions = validated_steps
                else:
                    raise ValueError("Instructions list cannot be empty")
            else:
                raise TypeError("Instructions must be a list")
        else:
            raise ValueError("Instructions cannot be None")

        if servings is not None:
            if isinstance(servings, bool):
                raise TypeError("Servings must be a number")
            if isinstance(servings, (int, float)):
                if servings > 0:
                    if isinstance(servings, float):
                        if servings == int(servings):
                            self.servings = int(servings)
                        else:
                            self.servings = servings
                    else:
                        self.servings = servings
                else:
                    raise ValueError("Servings must be positive")
            else:
                raise TypeError("Servings must be a number")
        else:
            raise ValueError("Servings cannot be None")

    def scale(self, factor: float) -> "Recipe":
        if factor is None:
            raise ValueError("Factor cannot be None")
        if isinstance(factor, bool):
            raise TypeError("Factor must be a number")
        if not isinstance(factor, (int, float)):
            raise TypeError("Factor must be a number")
        if factor <= 0:
            raise ValueError("Factor must be positive")

        new_servings_raw = self.servings * factor
        if isinstance(new_servings_raw, float):
            if new_servings_raw == int(new_servings_raw):
                new_servings = int(new_servings_raw)
            else:
                new_servings = round(new_servings_raw, 2)
        else:
            new_servings = new_servings_raw

        scaled_ingredients = []
        for ingredient in self.ingredients:
            parts = ingredient.split()
            if len(parts) == 0:
                scaled_ingredients.append(ingredient)
            elif len(parts) == 1:
                try:
                    amount = float(parts[0])
                    scaled = amount * factor
                    if scaled == int(scaled):
                        scaled_ingredients.append(str(int(scaled)))
                    else:
                        scaled_ingredients.append(str(round(scaled, 2)))
                except ValueError:
                    scaled_ingredients.append(ingredient)
            else:
                try:
                    amount = float(parts[0])
                    scaled = amount * factor
                    if scaled == int(scaled):
                        new_amount = str(int(scaled))
                    else:
                        new_amount = str(round(scaled, 2))
                    rest = " ".join(parts[1:])
                    scaled_ingredients.append(new_amount + " " + rest)
                except ValueError:
                    scaled_ingredients.append(ingredient)

        return Recipe(self.name, scaled_ingredients, list(self.instructions), new_servings)

    def to_dict(self) -> dict:
        result = {}
        if self.name is not None:
            result["name"] = self.name
        else:
            result["name"] = ""
        if self.ingredients is not None:
            if len(self.ingredients) > 0:
                result["ingredients"] = list(self.ingredients)
            else:
                result["ingredients"] = []
        else:
            result["ingredients"] = []
        if self.instructions is not None:
            if len(self.instructions) > 0:
                result["instructions"] = list(self.instructions)
            else:
                result["instructions"] = []
        else:
            result["instructions"] = []
        if self.servings is not None:
            result["servings"] = self.servings
        else:
            result["servings"] = 1
        return result

    @classmethod
    def from_dict(cls, data: dict) -> "Recipe":
        if data is None:
            raise ValueError("Data cannot be None")
        if not isinstance(data, dict):
            raise TypeError("Data must be a dict")
        if "name" not in data:
            raise KeyError("name")
        if "ingredients" not in data:
            raise KeyError("ingredients")
        if "instructions" not in data:
            raise KeyError("instructions")
        name = data["name"]
        ingredients = data["ingredients"]
        instructions = data["instructions"]
        if "servings" in data:
            servings = data["servings"]
        else:
            servings = 1
        return cls(name, ingredients, instructions, servings)

    def __repr__(self) -> str:
        if self.servings is not None:
            if self.servings == 1:
                serving_str = "1 serving"
            else:
                serving_str = f"{self.servings} servings"
        else:
            serving_str = "unknown servings"
        if self.ingredients is not None:
            ingredient_count = len(self.ingredients)
        else:
            ingredient_count = 0
        return f"Recipe('{self.name}', {ingredient_count} ingredients, {serving_str})"


class RecipeBook:
    def __init__(self):
        self._recipes: dict[str, Recipe] = {}

    def add(self, recipe: Recipe) -> None:
        if recipe is None:
            raise ValueError("Recipe cannot be None")
        if not isinstance(recipe, Recipe):
            raise TypeError("Must be a Recipe instance")
        if recipe.name is None:
            raise ValueError("Recipe name cannot be None")
        if not isinstance(recipe.name, str):
            raise TypeError("Recipe name must be a string")
        if len(recipe.name) == 0:
            raise ValueError("Recipe name cannot be empty")
        if recipe.name in self._recipes:
            raise ValueError(f"Recipe '{recipe.name}' already exists")
        self._recipes[recipe.name] = recipe

    def get(self, name: str) -> Recipe:
        if name is None:
            raise KeyError("name")
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        if name not in self._recipes:
            raise KeyError(name)
        return self._recipes[name]

    def remove(self, name: str) -> None:
        if name is None:
            raise KeyError("name")
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        if name not in self._recipes:
            raise KeyError(name)
        del self._recipes[name]

    def list_names(self) -> list[str]:
        result = []
        for key in self._recipes:
            result.append(key)
        result_sorted = []
        for i in range(len(result)):
            min_idx = i
            for j in range(i + 1, len(result)):
                if result[j] < result[min_idx]:
                    min_idx = j
            result[i], result[min_idx] = result[min_idx], result[i]
            result_sorted.append(result[i])
        return result_sorted

    def search(self, keyword: str) -> list[Recipe]:
        if keyword is None:
            raise ValueError("Keyword cannot be None")
        if not isinstance(keyword, str):
            raise TypeError("Keyword must be a string")
        if len(keyword.strip()) == 0:
            raise ValueError("Keyword cannot be blank")

        results = []
        keyword_lower = keyword.lower()

        for name, recipe in self._recipes.items():
            found = False
            if name is not None:
                if isinstance(name, str):
                    if keyword_lower in name.lower():
                        found = True
            if not found:
                if recipe.ingredients is not None:
                    for ingredient in recipe.ingredients:
                        if not found:
                            if ingredient is not None:
                                if isinstance(ingredient, str):
                                    if keyword_lower in ingredient.lower():
                                        found = True
            if not found:
                if recipe.instructions is not None:
                    for step in recipe.instructions:
                        if not found:
                            if step is not None:
                                if isinstance(step, str):
                                    if keyword_lower in step.lower():
                                        found = True
            if found:
                results.append(recipe)

        return results

    def __len__(self) -> int:
        count = 0
        for _ in self._recipes:
            count += 1
        return count
