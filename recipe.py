class Recipe:
    def __init__(self, name: str, ingredients: list[str], instructions: list[str], servings: int = 1):
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions
        self.servings = servings

    def scale(self, factor: float) -> "Recipe":
        raise NotImplementedError

    def to_dict(self) -> dict:
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data: dict) -> "Recipe":
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError


class RecipeBook:
    def __init__(self):
        self._recipes: dict[str, Recipe] = {}

    def add(self, recipe: Recipe) -> None:
        raise NotImplementedError

    def get(self, name: str) -> Recipe:
        raise NotImplementedError

    def remove(self, name: str) -> None:
        raise NotImplementedError

    def list_names(self) -> list[str]:
        raise NotImplementedError

    def search(self, keyword: str) -> list[Recipe]:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError
