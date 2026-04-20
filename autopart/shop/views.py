from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Avg
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Product, Category, Brand, Order, OrderItem
from decimal import Decimal


def product_list(request):
    products = Product.available_objects.all()[:4]
    categories = Category.objects.all()
    return render(request, 'products.html', {'products': products, 'categories': categories})


def catalog_view(request):
    products_list = Product.available_objects.all().exclude(price__lt=1).order_by('-price')

    selected_categories = request.GET.getlist('category')
    if selected_categories:
        products_list = products_list.filter(category_id__in=selected_categories)

    avg_price = products_list.aggregate(Avg('price'))['price__avg']

    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.get_page(page_number)
    except (PageNotAnInteger, EmptyPage):
        page_obj = paginator.page(1)

    categories = Category.objects.all()
    brands = Brand.objects.all()

    return render(request, 'catalog.html', {
        'products': page_obj,
        'categories': categories,
        'brands': brands,
        'avg_price': avg_price,
        'selected_categories': [int(x) for x in selected_categories]
    })


def cart_add(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    cart[p_id] = cart.get(p_id, 0) + 1
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', 'catalog'))


def cart_remove(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    if p_id in cart:
        del cart[p_id]
    request.session['cart'] = cart
    return redirect('cart_detail')


def cart_detail(request):
    cart = request.session.get('cart', {})
    items = []
    total = Decimal('0.00')
    for p_id, qty in cart.items():
        product = get_object_or_404(Product, id=p_id)
        sub = product.price * qty
        total += sub
        items.append({'product': product, 'qty': qty, 'sub': sub})

    discount = total * Decimal('0.1')
    final_price = total - discount

    return render(request, 'cart.html', {
        'cart_items': items,
        'total_price': total,
        'discount': discount,
        'final_price': final_price
    })


def checkout(request):
    cart = request.session.get('cart', {})
    if not cart: return redirect('catalog')
    if not request.user.is_authenticated: return redirect('register')
    order = Order.objects.create(user=request.user, status='new')
    for p_id, qty in cart.items():
        product = get_object_or_404(Product, id=p_id)
        OrderItem.objects.create(order=order, product=product, price=product.price, quantity=qty)
    request.session['cart'] = {}
    return render(request, 'order_success.html', {'order': order})


def delivery_view(request):
    return render(request, 'delivery.html')


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save();
            login(request, user)
            return redirect('products')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})
