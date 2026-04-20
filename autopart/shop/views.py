from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Product, Category, Brand


def product_list(request):
    products = Product.objects.all()[:4]  # Берем первые 4 товара
    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories
    }
    return render(request, 'products.html', context)



def catalog_view(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    brands = Brand.objects.all()
    selected_categories = request.GET.getlist('category')
    selected_brands = request.GET.getlist('brand')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')


    if selected_categories:
        products = products.filter(category_id__in=selected_categories)


    if selected_brands:
        products = products.filter(brand_id__in=selected_brands)


    if min_price:
        products = products.filter(price__gte=min_price)


    if max_price:
        products = products.filter(price__lte=max_price)


    selected_categories = [int(x) for x in selected_categories]
    selected_brands = [int(x) for x in selected_brands]

    context = {
        'products': products,
        'categories': categories,
        'brands': brands,
        'selected_categories': selected_categories,
        'selected_brands': selected_brands,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'catalog.html', context)



def delivery_view(request):
    return render(request, 'delivery.html')



def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})



def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('products')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})