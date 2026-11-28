from django.shortcuts import render

from .models import Category


def home(request):
    return render(request, "home.html", {"categories": Category.objects.all()})
