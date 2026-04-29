from django.shortcuts import render, get_object_or_404, redirect

from products.cart import Cart
from .models import Category, Product
from django.http import HttpResponse

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    return render(request, 'products/list.html', {'category': category, 'categories': categories, 'products': products})


def product_detail(request, slug):
    # ვიღებთ პროდუქტს სლაგის მიხედვით, ან ვაბრუნებთ 404-ს
    product = get_object_or_404(Product, slug=slug, available=True)
    return render(request, 'products/detail.html', {'product': product})


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    return redirect('products:cart_detail') # ამას ახლა შევქმნით

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'products/cart_detail.html', {'cart': cart})

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('products:cart_detail')


def change_quantity(request, product_id):
    if request.method == 'POST':
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))
        cart.add(product=product, quantity=quantity, override_quantity=True)
        
        # თუ AJAX მოთხოვნაა, უბრალოდ წარმატებას ვუგზავნით
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or True:
            return HttpResponse(status=200)
            
    return redirect('products:cart_detail')