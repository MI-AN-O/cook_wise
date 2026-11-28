from django.shortcuts import get_object_or_404, render

from .models import Category, Recipe


def home(request):
    # Project-level template: templates/home.html
    return render(request, "home.html", {"categories": Category.objects.all()})


def recipe_list(request):
    # App-level template: recipes/templates/recipes/recipe_list.html
    recipes = Recipe.objects.select_related("category", "author")
    return render(request, "recipes/recipe_list.html", {"title": "All recipes", "recipes": recipes})


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    recipes = category.recipes.select_related("author")
    return render(request, "recipes/recipe_list.html", {
        "title": category.name,
        "tagline": category.tagline,
        "recipes": recipes,
    })


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(request, "recipes/recipe_detail.html", {"recipe": recipe})
