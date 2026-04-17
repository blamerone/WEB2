from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Product, Category, Brand


# 1. ГЛАВНАЯ СТРАНИЦА (Отображает 4 популярных товара и список категорий)
def product_list(request):
    products = Product.objects.all()[:4]  # Берем первые 4 товара
    categories = Category.objects.all()

    context = {
        'products': products,
        'categories': categories
    }
    return render(request, 'products.html', context)


# 2. КАТАЛОГ (Полный список товаров с системой фильтрации)
def catalog_view(request):
    # Получаем все товары, категории и бренды из базы
    products = Product.objects.all()
    categories = Category.objects.all()
    brands = Brand.objects.all()

    # Получаем данные из фильтров (параметры GET в URL)
    # getlist используется для чекбоксов
    selected_categories = request.GET.getlist('category')
    selected_brands = request.GET.getlist('brand')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    # Фильтрация по категориям
    if selected_categories:
        products = products.filter(category_id__in=selected_categories)

    # Фильтрация по брендам
    if selected_brands:
        products = products.filter(brand_id__in=selected_brands)

    # Фильтрация по минимальной цене
    if min_price:
        products = products.filter(price__gte=min_price)

    # Фильтрация по максимальной цене
    if max_price:
        products = products.filter(price__lte=max_price)

    # Преобразуем выбранные ID в числа для корректного отображения галочек в шаблоне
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


# 3. СТРАНИЦА ДОСТАВКИ
def delivery_view(request):
    return render(request, 'delivery.html')


# 4. СТРАНИЦА ОДНОГО ТОВАРА
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


# 5. РЕГИСТРАЦИЯ ПОЛЬЗОВАТЕЛЯ
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Автоматический вход после регистрации
            return redirect('products')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})