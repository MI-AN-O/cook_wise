from django.db import migrations

CATEGORIES = [
    ("sweets", "Sweets", "Bake it like you mean it.", "pexels-catscoming-3752075.jpg"),
    ("spicy", "Spicy", "A little goes a long way.", "pexels-pixabay-70842.jpg"),
    ("main-dishes", "Main dishes", "Find your next favourite dish.", "pexels-catscoming-1907244.jpg"),
    ("appetisers", "Appetisers", "Small bites to start the meal right.", "IMAGE7.jpeg"),
]


def add_categories(apps, schema_editor):
    Category = apps.get_model("recipes", "Category")
    for slug, name, tagline, image in CATEGORIES:
        Category.objects.create(slug=slug, name=name, tagline=tagline, image=image)


def remove_categories(apps, schema_editor):
    Category = apps.get_model("recipes", "Category")
    Category.objects.filter(slug__in=[c[0] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("recipes", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_categories, remove_categories),
    ]
