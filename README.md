# bare-recipe

A scaffold for a Python recipe app, ready for test-driven development.

## Structure

```
bare-recipe/
├── recipe.py          # Recipe and RecipeBook classes (stubs)
├── requirements.txt
└── tests/
    ├── conftest.py    # Shared pytest fixtures
    └── test_recipe.py # Test suites (empty, ready to fill)
```

## Setup

```bash
pip install -r requirements.txt
```

## Running tests

```bash
pytest
```

## Domain model

**`Recipe`** — a single recipe with a name, ingredients list, instructions list, and serving count.  
Key operations: `scale(factor)`, `to_dict()`, `from_dict(data)`.

**`RecipeBook`** — a named collection of recipes.  
Key operations: `add`, `get`, `remove`, `list_names`, `search`.
