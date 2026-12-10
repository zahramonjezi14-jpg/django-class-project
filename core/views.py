from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import ValidationError
from django.contrib import messages
from .models import Product


def home(request):
    products = Product.objects.all().order_by('-id')
    return render(request, 'home.html', {'products': products})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def dashboard(request):
    products = Product.objects.all()
    return render(request, 'dashboard.html', {'products': products})

