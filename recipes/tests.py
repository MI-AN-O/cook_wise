from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import RecipeForm
from .models import Category, Recipe


class PageTests(TestCase):
    def test_home_shows_categories(self):
        response = self.client.get(reverse("recipes:home"))
        self.assertContains(response, "Sweets")

    def test_category_page_shows_only_its_recipes(self):
        response = self.client.get(reverse("recipes:category_detail", args=["sweets"]))
        self.assertContains(response, "Mandazi")
        self.assertNotContains(response, "Chapati")

    def test_unknown_category_is_404(self):
        response = self.client.get(reverse("recipes:category_detail", args=["soups"]))
        self.assertEqual(response.status_code, 404)


class RecipeFormTests(TestCase):
    def test_needs_two_ingredients(self):
        form = RecipeForm({
            "title": "Tea",
            "category": Category.objects.first().pk,
            "ingredients": "tea leaves",
            "instructions": "Boil.",
        })
        self.assertIn("ingredients", form.errors)


class PermissionTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user("wanjiru", password="pass12345!")
        User.objects.create_user("otieno", password="pass12345!")
        self.recipe = Recipe.objects.create(
            title="Githeri",
            category=Category.objects.get(slug="main-dishes"),
            author=self.author,
            ingredients="2 cups maize\n1 cup beans",
            instructions="Boil together until soft.",
        )

    def test_add_recipe_requires_login(self):
        response = self.client.get(reverse("recipes:recipe_create"))
        self.assertRedirects(response, "/accounts/login/?next=/recipes/new/")

    def test_new_recipe_belongs_to_logged_in_user(self):
        self.client.login(username="otieno", password="pass12345!")
        self.client.post(reverse("recipes:recipe_create"), {
            "title": "Ugali",
            "category": Category.objects.get(slug="main-dishes").pk,
            "ingredients": "2 cups maize flour\n3 cups water",
            "instructions": "Boil water, add flour, stir until firm.",
        })
        self.assertEqual(Recipe.objects.get(title="Ugali").author.username, "otieno")

    def test_other_user_cannot_edit_or_delete(self):
        self.client.login(username="otieno", password="pass12345!")
        self.assertEqual(self.client.get(reverse("recipes:recipe_update", args=[self.recipe.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("recipes:recipe_delete", args=[self.recipe.pk])).status_code, 404)
        self.assertTrue(Recipe.objects.filter(pk=self.recipe.pk).exists())

    def test_author_can_delete(self):
        self.client.login(username="wanjiru", password="pass12345!")
        self.client.post(reverse("recipes:recipe_delete", args=[self.recipe.pk]))
        self.assertFalse(Recipe.objects.filter(pk=self.recipe.pk).exists())
