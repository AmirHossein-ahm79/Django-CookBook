from django.contrib import messages
from django.shortcuts import redirect, render

from .models import Recipe


def home(request):
    recipes = Recipe.objects.all()
    return render(request, "home.html", {"recipes": recipes})


def recipe(request, recipe_id):
    recipe = Recipe.objects.get(id=recipe_id)
    return render(request, "recipe.html", {"recipe": recipe})


def delete(request, recipe_id):
    Recipe.objects.get(id=recipe_id).delete()
    messages.success(request, "Recipe Deleted successfully!", "success")
    return redirect("home")
