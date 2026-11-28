from django.db import migrations

RECIPES = [
    ("Chapati", "main-dishes", 40,
     ["2 cups flour", "1 cup warm water", "2 tablespoons oil", "1 teaspoon salt"],
     "Mix flour and salt, add water and knead into a soft dough. Rest for 20 minutes. "
     "Roll out, brush with oil, coil and roll again. Cook on a hot pan until golden on both sides."),
    ("Mandazi", "sweets", 50,
     ["3 cups flour", "1/2 cup sugar", "1 cup coconut milk", "2 teaspoons baking powder", "Oil for frying"],
     "Mix the dry ingredients, add coconut milk and knead. Rest for 30 minutes, roll out, "
     "cut into triangles and deep fry until golden."),
    ("Pili Pili Chicken Wings", "spicy", 45,
     ["500g chicken wings", "2 bird's eye chillies", "1 tablespoon lemon juice", "2 cloves garlic", "Salt"],
     "Blend chillies, garlic, lemon juice and salt. Coat the wings and roast at 200°C for 35 minutes, turning once."),
    ("Samosas", "appetisers", 60,
     ["250g minced beef", "1 onion, chopped", "Samosa pastry sheets", "1 teaspoon curry powder", "Oil for frying"],
     "Fry the mince with onion and curry powder. Fill the pastry, fold into triangles and deep fry until crisp."),
]


def add_recipes(apps, schema_editor):
    Category = apps.get_model("recipes", "Category")
    Recipe = apps.get_model("recipes", "Recipe")
    for title, slug, prep_time, ingredients, instructions in RECIPES:
        Recipe.objects.create(
            title=title,
            category=Category.objects.get(slug=slug),
            prep_time=prep_time,
            ingredients="\n".join(ingredients),
            instructions=instructions,
        )


def remove_recipes(apps, schema_editor):
    Recipe = apps.get_model("recipes", "Recipe")
    Recipe.objects.filter(author__isnull=True, title__in=[r[0] for r in RECIPES]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("recipes", "0002_add_categories"),
    ]

    operations = [
        migrations.RunPython(add_recipes, remove_recipes),
    ]
