from django.shortcuts import render

# Temporary data - this moves into the database in Step 3
CATEGORIES = {
    "sweets": {"name": "Sweets", "tagline": "Bake it like you mean it.", "image": "pexels-catscoming-3752075.jpg"},
    "spicy": {"name": "Spicy", "tagline": "A little goes a long way.", "image": "pexels-pixabay-70842.jpg"},
    "main-dishes": {"name": "Main dishes", "tagline": "Find your next favourite dish.", "image": "pexels-catscoming-1907244.jpg"},
    "appetisers": {"name": "Appetisers", "tagline": "Small bites to start the meal right.", "image": "IMAGE7.jpeg"},
}


def home(request):
    return render(request, "home.html", {"categories": CATEGORIES})
