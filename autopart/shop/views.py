from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Avg, Count
from .models import Product, Category, Brand
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


def catalog_view(request):

    products_list = Product.available_objects.all().exclude(price__lt=10).order_by('-price')

    selected_categories = request.GET.getlist('category')


    if selected_categories:
        products_list = products_list.filter(category_id__in=selected_categories)


    avg_price = products_list.aggregate(Avg('price'))['price__avg']


    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.get_page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    brands = Brand.objects.all()


    selected_categories = [int(x) for x in selected_categories]

    return render(request, 'catalog.html', {
        'products': page_obj,
        'brands': brands,
        'avg_price': avg_price,
        'selected_categories': selected_categories,
    })



def product_list(request):
    products = Product.available_objects.all()[:4]
    categories = Category.objects.all()
    return render(request, 'products.html', {'products': products, 'categories': categories})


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