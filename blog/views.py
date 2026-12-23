<<<<<<< HEAD

from django.shortcuts import render


def home(request):
    return render(request, "blog/home.html")


def about(request):
    return render(
        request,
        "blog/about.html",
        {"team": "DjangoBlog Team"}
    )


def contact(request):
    return render(request, "blog/contact.html")
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> a05a5c79aa06cde29b1914b33b8cbb7c3a77c1f0
