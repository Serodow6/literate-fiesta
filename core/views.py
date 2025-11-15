from django.shortcuts import render
from core.models import *


def home(request):
    products = Product.objects.order_by('-id')[:4]
    context = {
        'products':products
    }
    return render(request, 'index.html',context)

def about(request):
    return render(request, 'about-us.html')

def product(request):
    return render(request, 'product.html')